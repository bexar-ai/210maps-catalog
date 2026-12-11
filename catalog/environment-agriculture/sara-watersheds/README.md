# SARA Major Watersheds (San Antonio River Basin)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-watersheds/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Boundaries of the 6 major San Antonio River Authority (SARA) watershed master-planning basins — Upper San Antonio, Lower San Antonio, Salado, Leon, Medina, and Cibolo — derived from USGS HUC-8 and HUC-10 Watershed Boundary Dataset polygons.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- All 6 SARA major watersheds ranked by square miles
SELECT Label, HUC_89, AREA_SQMI, AREA_ACRES
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet')
ORDER BY AREA_SQMI DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS sequential feature identifier. |
| `HUC_89` | `string` | USGS 8-digit Hydrologic Unit Code (`12100301`–`12100304`). |
| `Label` | `string` | Major SARA watershed name (`Upper San Antonio`, `Lower San Antonio`, `Salado`, `Leon`, `Medina`, `Cibolo`). |
| `AREA_ACRES` | `integer` | Watershed area in acres. |
| `AREA_SQMI` | `double` | Watershed area in square miles. |
| `HUC_10` | `integer` | Truncated integer HUC-10 code (`0` where watershed corresponds to an 8-digit HUC). |
| `Shape_Leng` | `double` | Legacy shapefile perimeter in US survey feet. |
| `Shape__Area` | `double` | ArcGIS system polygon area in `EPSG:2278` square feet. |
| `Shape__Length` | `double` | ArcGIS system polygon perimeter in `EPSG:2278` feet. |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Identifying which major SARA watershed master plan (Upper San Antonio, Salado, Leon, Medina, Cibolo, Lower San Antonio) governs any San Antonio address or project.
- Aggregating floodplain structures, HALT flood sensors, water-quality sites, or impervious cover by major watershed.
- Providing clean basin context beneath `sara-creeks-rivers` and `fema-floodplains`.

## Application Limitations & Inappropriate Uses

- Represents major HUC-8 / HUC-10 watershed planning units rather than fine-scale sub-basins or municipal storm-drainage catchments; for finer HUC-12 subwatersheds see the USGS/TxGIO WBD layer.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84) covering the full 4,193 sq. mi. San Antonio River Basin.
- `HUC_10` is `0` on the 4 HUC-8 watersheds (`Lower San Antonio`, `Medina`, `Cibolo`, `Upper San Antonio`?) and populated (`121003010`/`121003020`) on HUC-10 sub-basins; check `HUC_89` for the 8-digit hydrologic unit code.

## Official References & Provenance

- **Authoritative upstream source:** [SARA ArcGIS Online sara_watersheds_cloud FeatureServer Layer 0](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/arcgis/rest/services/sara_watersheds_cloud/FeatureServer/0)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/)
- **License:** `other` ([San Antonio River Authority Public GIS Services](https://www.sariverauthority.org/))
- [SARA Watershed Master Plans](https://www.sariverauthority.org/flood-safety/watershed-master-plans/) — Regional watershed flood modeling and capital planning
