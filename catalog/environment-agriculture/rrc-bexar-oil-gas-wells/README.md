# Texas RRC Oil & Gas Wells, Orphan Wells & Injection Wells (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/rrc-bexar-oil-gas-wells/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

All 12,248 Railroad Commission of Texas (RRC) mapped oil and gas well surface locations in Bexar County (`API LIKE '029%'`), enriched with official RRC Orphan Well (`57` wells) and Injection/Disposal Well (`7` wells) flags across the Somerset, Gas Ridge, Cooksey, and southern Bexar fields.

Dense historic shallow-oil production along southern Bexar County (Somerset, Southton, Gas Ridge, Cooksey fields) leaves thousands of legacy plugged and active wells plus active state-tracked orphan wells near rapidly urbanizing subdivisions.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT well_status_category, count(*) AS wells,
       count(*) FILTER (WHERE is_orphan) AS orphan_wells,
       count(*) FILTER (WHERE is_injection_disposal) AS inj_wells
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet')
GROUP BY well_status_category
ORDER BY wells DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, count(*) AS total_wells, count(*) FILTER (WHERE w.is_orphan) AS orphan_wells
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet') w
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(w.geometry, z.geometry)
GROUP BY z.ZIP
ORDER BY orphan_wells DESC, total_wells DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `UNIQID` | `integer` | RRC GIS unique numeric well identifier. |
| `API` | `string` | 8-digit Texas API well number (`029` county code for Bexar + 5-digit unique well ID). |
| `GIS_API5` | `string` | 5-digit well suffix within Bexar County. |
| `GIS_WELL_NUMBER` | `string` | Operator lease well number label. |
| `SYMNUM` | `integer` | Numeric RRC map symbol code corresponding to `GIS_SYMBOL_DESCRIPTION`. |
| `GIS_SYMBOL_DESCRIPTION` | `string` | Official Railroad Commission well status/type description (e.g., `Oil Well`, `Plugged Oil Well`, `Dry Hole`). |
| `well_status_category` | `string` | Normalized status category elevating `Orphan Well` and `Injection / Disposal` flags above base RRC well symbols. |
| `is_orphan` | `boolean` | True when the well's `API` appears in RRC Public Viewer Layer 2 (`Orphan Wells` — inactive, non-compliant wells eligible for state plugging). |
| `is_injection_disposal` | `boolean` | True when the well's `API` appears in RRC Public Viewer Layer 4 (`Injection/Disposal`). |
| `RELIAB` | `string` | RRC spatial location reliability code. |
| `GIS_LOCATION_SOURCE` | `string` | Digitization/survey provenance of the surface well coordinate. |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Screening residential development parcels in southern Bexar County for proximity to active, plugged, or orphan oil/gas wellbores.
- Monitoring RRC-designated orphan wells (`is_orphan = true`) and Underground Injection Control disposal wells (`is_injection_disposal = true`).
- Cross-referencing well `API` numbers against RRC online completion reports and groundwater aquifer boundaries (`edwards-aquifer-zones`).

## Application Limitations & Inappropriate Uses

- Historic well locations digitized from legacy hardcopy maps (`GIS_LOCATION_SOURCE`) can have tens to hundreds of feet of positional uncertainty — always conduct a physical survey and official RRC wellbore search prior to grading or construction.
- Filtered by Texas county API prefix `029%` (Bexar County); wells just across the Atascosa or Wilson County lines carry prefixes `013%` or `493%`.

## Known Biases, Caveats & Data Preparation

- Contains 12,248 exact Bexar County wells (`API LIKE '029%'`) joined by `API` against RRC Layer 2 (57 orphan wells) and Layer 4 (7 injection/disposal wells).
- Redundant NAD27/NAD83 coordinate columns (`GIS_LAT27`, `GIS_LONG27`, `GIS_LAT83`, `GIS_LONG83`) were dropped because `geometry` stores WGS84 coordinates in `EPSG:4326`.

## Official References & Provenance

- **Authoritative upstream source:** [Texas RRC Public GIS Viewer MapServer Layers 1 (Wells), 2 (Orphan Wells) & 4 (Injection/Disposal)](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/1)
- **Producer:** [Railroad Commission of Texas (RRC)](https://www.rrc.texas.gov/resource-center/research/gis-viewer/)
- **License:** `other` ([Railroad Commission of Texas Public GIS Open Data](https://www.rrc.texas.gov/about-us/organization-activities/open-records/))
- [Railroad Commission of Texas Public GIS Viewer](https://gis.rrc.texas.gov/GISViewer/) — Interactive RRC well, pipeline, and lease map
- [RRC Orphan Well Plugging Program](https://www.rrc.texas.gov/oil-and-gas/environmental-cleanup-programs/state-managed-plugging/) — State-funded orphan well remediation information
