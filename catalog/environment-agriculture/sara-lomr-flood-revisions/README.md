# SARA LOMR & LOMC Floodplain Map Revisions (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-lomr-flood-revisions/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

470 FEMA Letters of Map Revision (LOMR) and Letters of Map Change (LOMC) polygons in Bexar County tracked by the San Antonio River Authority (SARA), spanning effective years 2010–2027 with FEMA case numbers, flooding sources, communities, and official LOMR PDF document identifiers.

Essential companion to `fema-floodplains`: shows post-DFIRM engineering revisions where channel improvements, culverts, detention ponds, or subdivision grading formally modified regulatory FEMA floodplain boundaries.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT effective_year, count(*) AS revisions, round(sum(area_acres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet')
WHERE effective_year IS NOT NULL
GROUP BY effective_year
ORDER BY effective_year DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT l.Case_No, l.Identifier, l.Fld_Source, l.Effec_Date, l.PDF
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet') l
WHERE l.bbox.xmin <= -98.4936 AND l.bbox.xmax >= -98.4936
  AND l.bbox.ymin <= 29.4241 AND l.bbox.ymax >= 29.4241
  AND ST_Intersects(l.geometry, ST_Point(-98.4936, 29.4241));
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | Upstream ArcGIS sequential feature identifier. |
| `Case_No` | `string` | Official FEMA LOMR/LOMC case number (e.g., `19-06-2038R`, `19-06-3386P`). |
| `Effec_Date` | `string` | FEMA revision effective date string (`MM-DD-YYYY`) as recorded by SARA. |
| `effective_year` | `integer` | Four-digit effective year parsed from `Effec_Date` for time-series filtering and styling. |
| `Identifier` | `string` | Development, subdivision, bridge, or engineering project name associated with the revision. |
| `Fld_Source` | `string` | Creek, river, or tributary flooding source revised by the LOMR. |
| `PDF` | `string` | FEMA LOMR determination PDF filename stem (e.g., `19-06-2038R-480045`) lookup key on FEMA Map Service Center. |
| `Community` | `string` | NFIP participating municipality or county jurisdiction (e.g., `San Antonio`, `Bexar County`, `Alamo Heights`). |
| `fema_msc_search_url` | `string` | Link to the FEMA Flood Map Service Center advanced search portal to retrieve the official LOMR PDF by `Case_No`. |
| `area_acres` | `double` | Polygon footprint area in acres computed in `EPSG:2278` (NAD83 / Texas South Central). |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Checking whether a parcel or creek corridor has an active post-DFIRM FEMA LOMR superseding older flood insurance rate panels.
- Tracking rapid suburban development and drainage modification hotspots across Bexar County creeks by `effective_year`.
- Looking up official FEMA `Case_No` and `PDF` IDs for engineering due diligence and lender flood determinations.

## Application Limitations & Inappropriate Uses

- For binding National Flood Insurance Program (NFIP) determinations, always download the signed FEMA LOMR determination document from the FEMA Map Service Center using `Case_No`.
- Internal SARA network file share paths (`Data_Link` on `S:\Projects\...`) were stripped during ingestion because they are not publicly accessible outside SARA's intranet; use `Case_No` and `PDF` on FEMA MSC instead.

## Known Biases, Caveats & Data Preparation

- Spatially filtered to polygons intersecting the official Bexar County boundary.
- Effective dates span 2010–2027; a small fraction of pending or legacy records may have a null `effective_year`.
- Multiple LOMRs can overlap along the same creek reach when successive revisions amend earlier studies.

## Official References & Provenance

- **Authoritative upstream source:** [SARA wse_d2mr_carto_lomr_ro_view FeatureServer Layer 0](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/wse_d2mr_carto_lomr_ro_view/FeatureServer/0)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/)
- **License:** `other` ([San Antonio River Authority Public Engineering GIS Data](https://www.sariverauthority.org/data-hub/))
- [FEMA Flood Map Service Center](https://msc.fema.gov/portal/advanceSearch) — Search official FEMA LOMR/LOMC PDFs by Case Number
- [SARA Floodplain Management & D2MR Portal](https://www.sariverauthority.org/floodplain-management/) — SARA Digital Data & Map Repository overview
