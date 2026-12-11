# Upstream City of San Antonio Open Data Bugs & Quirks

This document records verifiable bugs, coordinate errors, metadata defects, API quirks, and coding caveats observed while auditing and mirroring [Open Data SA](https://data.sanantonio.gov/) (`CKAN 2.9.11`), the [CoSA GIS Open Data Hub](https://opendata-cosagis.opendata.arcgis.com/), the [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/), and the CoSA ArcGIS Online organization (`services.arcgis.com/g1fRTDLeMgspWrYp`) into **210maps** (`https://data.source.coop/isaaccorley/210maps/catalog.json`).

All counts and symptoms were verified directly against live upstream endpoints on **2026-12-06**.

---

## 1. Security / Hijacked Link in Official Metadata

### Hijacked domain `sabexarcountmein.org` in `redistricted-council-districts-2022`
- **Upstream dataset:** `redistricted-council-districts-2022` (CoSA GIS Open Data Hub / CKAN)
- **Symptom:** The official upstream metadata description links to `https://www.sabexarcountmein.org/`, a lapsed census/redistricting campaign domain that now redirects to an unrelated gambling spam site (`bandarsingaporetogel.com`).
- **210maps handling:** Stripped the hijacked URL from STAC descriptions, `README.md`, and `AGENTS.md`, and excluded it from all curated reference lists.

---

## 2. Coordinate Reference System & Geometry Defects

### Mixed `EPSG:2278` and `EPSG:4326` inside the same CSV X/Y columns
- **Upstream datasets:** Four native CKAN CSV datasets from Accela / 311 (`service-calls`, `building-permits`, `building-permit-applications`, `preliminary-plan-reviews`):
  - `city-services-permits/building-permits` (`permits_issued.csv`): mixes `EPSG:2278` Texas State Plane US survey feet (`328,655` rows, e.g., `2076498.5, 13708187.9`) with `EPSG:4326` WGS84 longitude/latitude (`153,749` rows, e.g., `-98.558092, 29.315051`) inside the same `X_COORD` / `Y_COORD` columns (`482,404` total valid points).
  - `city-services-permits/service-calls-311` (`allservicecalls.csv`): mixes `EPSG:2278` (`432,387` rows) with `EPSG:4326` (`83,385` rows, e.g., `-98.405318, 29.565929`) inside `XCOORD` / `YCOORD` (`515,772` total valid points).
  - `city-services-permits/building-permit-applications`: all `65,299` valid rows in `X_COORD` / `Y_COORD` are `EPSG:4326` lon/lat (not `EPSG:2278`).
  - `city-services-permits/preliminary-plan-reviews`: all `204` valid rows in `X-Coordinate` / `Y-Coordinate` are `EPSG:4326` lon/lat (the CSV also carries separate `Lat` / `Long` columns).
- **Symptom:** Any pipeline assuming a single CRS per file silently drops `302,637` valid San Antonio points (and crashes with empty/NaN bounding boxes on `building-permit-applications` and `preliminary-plan-reviews`).
- **210maps handling:** `tools/ingest_one.py` classifies each row by coordinate range (`-101 <= x <= -96` & `28 <= y <= 31` for `EPSG:4326` vs. `1.9e6 <= x <= 2.4e6` & `1.34e7 <= y <= 1.40e7` for `EPSG:2278`). Pure-WGS84 files stay in `EPSG:4326`; mixed files reproject WGS84 rows into `EPSG:2278` so all **+302,637** valid points are recovered with consistent geometry.

### Raw `EPSG:3857` meters mixed into `OGC:CRS84` GeoJSON (`covid-19-weekly-surveillance`)
- **Upstream dataset:** `public-health/covid-19-weekly-surveillance` (CoSA COVID-19 ArcGIS Feature Layer, `211` rows)
- **Symptom:** `90` of `211` rows emit raw Web Mercator (`EPSG:3857`) meter coordinates (e.g., `POINT (-10964328.642679 3430005.923596)`) inside an `OGC:CRS84` (`EPSG:4326`) response alongside normal degree coordinates (`POINT (-98.49424 29.42621)`). Reprojecting the layer to `EPSG:3857` overflows to `Inf`/`NaN` and breaks thumbnail rendering and map viewers.
- **210maps handling:** Detected out-of-degree-range coordinates matching Bexar County Web Mercator extents, reprojected those `90` geometries from `EPSG:3857` to `EPSG:4326`, and preserved all `211` rows with a valid San Antonio bounding box.

### Dummy `(0, 0)` geometries on citywide COVID-19 time-series Feature Layers
- **Upstream datasets:**
  - `public-health/covid-19-daily-surveillance` (`1,051` rows — upstream bbox `[-98.479013, 0.0, 0.0, 29.418038]`, only 1 distinct San Antonio point plus Null Island `(0, 0)` rows)
  - `public-health/covid-19-weekly-data` (`144` rows — upstream bbox `[0.0, 0.0, 0.0, 0.0]`)
  - `public-health/covid-19-weekly-lab-testing` (`160` rows — upstream bbox `[0.0, 0.0, 0.0, 0.0]`)
- **Symptom:** Citywide tabular time series were published as spatial ArcGIS Feature Layers filled with `(0, 0)` (Null Island) or single placeholder points, distorting spatial bounds and map previews.
- **210maps handling:** Converted all three to clean non-spatial ZSTD Parquet tables (`spatial=False`) preserving every row (`1,051`, `144`, `160`), with explicit Bexar County spatial coverage bounds in STAC metadata and no misleading PMTiles layer.

### 19 ArcGIS Feature Layers omit `extent` in layer JSON metadata
- **Upstream datasets:** `19` harvested ArcGIS Feature Layers (primarily boundary and public-safety layers).
- **Symptom:** Layer metadata (`?f=json`) omits the `extent` / spatial reference envelope, leaving CRS `None` during metadata-only discovery.
- **210maps handling:** Queried features directly with explicit CRS handling and computed authoritative GeoParquet and STAC `spatial.bbox` extents from actual geometries.

---

## 3. Portal API & Download Infrastructure Quirks

### Native CKAN S3 SigV4 `:443` redirect bug (`403` on `HEAD` and Python `urllib`)
- **Upstream endpoints:** All `59` native CKAN `/download/` URLs on `data.sanantonio.gov`.
- **Symptom:** Every download returns `HTTP 302` to `https://s3.amazonaws.com:443/og-production-open-data-sanantoniotx-892364687672/...` using a `GET`-signed AWS SigV4 presigned URL (`X-Amz-SignedHeaders=host`).
  - `HEAD` requests **always** fail with `HTTP 403`.
  - Python's standard-library `urllib.request` **also fails with `HTTP 403 SignatureDoesNotMatch` on `GET`**, because it forwards `Host: s3.amazonaws.com:443` whereas AWS signed `Host: s3.amazonaws.com`.
- **210maps handling:** Ingestion and weekly upstream update probes (`tools/ingest_one.py`, `tools/check_upstream_updates.py`) use `httpx` with `GET` and `Range: bytes=0-0` (instead of `HEAD`) to read `Last-Modified` and `Content-Range` total sizes cleanly without downloading full files.

### ArcGIS Hub `/api/download/v1` rejects Parquet (`400`) and throws `502` under concurrency
- **Upstream endpoint:** `opendata-cosagis.opendata.arcgis.com/api/download/v1`
- **Symptom:**
  - Requesting `parquet` or `geoparquet` returns `HTTP 400`.
  - Large/uncached layers (e.g., `CoSA Zoning`, `790,486` polygons) return asynchronous `HTTP 202 Accepted` jobs requiring polling.
  - Concurrent bursts (~12 parallel workers) triggered `8` transient `HTTP 502 Bad Gateway` errors (all succeeded on sequential retry).
- **210maps handling:** Bypassed Hub export downloads in favor of direct ArcGIS REST FeatureServer pagination (`services.arcgis.com/g1fRTDLeMgspWrYp/.../query` with `resultOffset` + `resultRecordCount`), where all `114/114` cataloged services support pagination and return `200 OK`.

### CKAN `datastore_search` 32,000-row hard pagination cap
- **Upstream endpoint:** `https://data.sanantonio.gov/api/3/action/datastore_search`
- **Symptom:** `limit` is hard-clamped at `32,000` rows per request, making JSON pagination impractical for multi-million-row SmartSA sensor tables (`street-light-sensor-data`, `7,815,434` rows across `12` DataStore tables).
- **210maps handling:** Streamed bulk exports via `/datastore/dump/<resource_id>` during ingestion, and used `datastore_search?resource_id=<id>&limit=0` only for lightweight row-count change checks in `tools/check_upstream_updates.py`.

---

## 4. Portal Metadata & Catalog Hygiene Issues

### Stale CKAN `resource.size` metadata (`1,078 MB` claimed vs. `1,488 MB` live)
- **Upstream portal:** `data.sanantonio.gov` native CKAN datasets (`59` S3 files).
- **Symptom:** Automated daily CSV overwrites in S3 do not update CKAN's `resource.size` field. Total metadata claims `1,078 MB` while live S3 objects total `1,488.34 MB` — for example, `service-calls` (`ALL SERVICE CALLS`) reports `0.98 MB` in CKAN versus **`165.3 MB`** live, and `sapd-offenses` reports `10.46 MB` versus **`55.4 MB`** live.
- **210maps handling:** Recorded exact byte sizes and SHA-256 digests (`file:size`, `file:checksum`) on every published Parquet/PMTiles asset and tracked live S3 `Content-Range` totals in `tools/sources.json`.

### Blank `frequency` on all 164 datasets & `license_id: null` on all 132 harvested datasets
- **Upstream portal:** `data.sanantonio.gov` (`package_search`).
- **Symptom:**
  - CKAN's structured `frequency` field is blank for **164/164** datasets.
  - All **132** ArcGIS-harvested datasets have `license_id: null` in CKAN, even though `120/132` carry CoSA's "as is" Open Data Disclaimer text in ArcGIS Online item metadata (and `12` carry the Esri Master License Agreement).
- **210maps handling:** Inferred real update cadences from live S3 `Last-Modified` and ArcGIS `editingInfo.dataLastEditDate`, set explicit SPDX/proprietary license links on all `154` collections (`CC-BY-4.0` for native CKAN; CoSA `https://www.sa.gov/Disclaimer` for CoSA GIS), and added a weekly GitHub Actions monitor (`check-upstream-updates.yml`).

### Non-downloadable Web Maps, broken HTTP `403` app, empty layer, and duplicates
- **Non-downloadable entries (`18`):** `14` Esri/EagleView Web Map basemap configurations harvested from CoSA GIS Hub + `4` COVID-19 Hub pages/apps (including `covid-19-indicators`, whose URL `https://cosacovid-cosagis.hub.arcgis.com/apps/055ec707a95e462281a5f0dbaa752a63` returns **`HTTP 403`**). Excluded from 210maps.
- **Empty spatial layer (`1`):** `proposed-annexation-areas` contains **`0` features** upstream. Excluded from 210maps.
- **Duplicates & stale overlaps:**
  - `311 All Service Calls` (ArcGIS Feature Service, `515,772` pts) duplicates native CKAN `service-calls` (`ALL SERVICE CALLS`), which also bundles `8` redundant topic-filtered subset CSVs. Deduplicated into a single `city-services-permits/service-calls-311` collection.
  - `Sidewalks` (`141,452` lines, `15` fields, older edit) vs. `CoSA Sidewalks` (`141,633` lines, `32` fields, actively updated). Kept the richer, actively updated `transportation/cosa-sidewalks`.
- **Misleading layer name (`Neighborhood_Boundaries`):** CoSA's uncataloged AGOL service `Neighborhood_Boundaries` covers only **`9` polygons** around the I-37/Downtown project area, not citywide San Antonio neighborhoods. Documented explicitly in `boundaries/neighborhood-boundaries` and cross-referenced to `boundaries/neighborhood-associations` (`326` citywide polygons).

---

## 5. Domain & Coding Caveats (Attested from CoSA PDF Data Preparation Guides)

Documented verbatim from the six official SAPD and SAFD data-preparation PDFs distributed alongside the CKAN CSVs:

- **SAFD `0` ZIP code sentinel (`fire-department-calls-for-service`, `fire-department-inspections`, `fire-department-arson-investigations`):** Null, inaccurate, or out-of-state ZIP codes are replaced with `0` rather than `NULL`. Always filter `zip_code <> '0'` / `zip_code != 0` before joining to Texas ZIP polygons (`782xx`).
- **SAPD `"Out of Jurisdiction"` ZIP label (`sapd-calls-for-service`, `sapd-offenses`, `sapd-arrests`):** Incidents outside SAPD jurisdiction use the literal string `"Out of Jurisdiction"` in ZIP / postal columns rather than a numeric ZIP or `NULL`.
- **SAPD Arrests exclude `"Cite & Release"` (`sapd-arrests`):** Citations issued under the Cite & Release program are excluded from the published Arrests table.
- **SAPD Offenses restricted to NIBRS Group A (`sapd-offenses`):** Published offenses include **NIBRS Group A** offenses only; Group B offenses and records coded `"Not Reportable to NIBRS"` are excluded upstream.

Each affected collection's `README.md` and `AGENTS.md` links back to the original upstream PDF guide via `rel: describedby` and documents these filters in tested DuckDB SQL examples.
