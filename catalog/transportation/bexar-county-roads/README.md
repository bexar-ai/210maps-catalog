# Bexar County Unincorporated Roads

**[Open in data browser](https://210maps.com/#/transportation/bexar-county-roads/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

County-maintained road centerlines and segments across unincorporated Bexar County published by Bexar County Public Works (`PW/CountyRoads/MapServer/0`). Fills suburban and rural roadway coverage beyond City of San Antonio municipal street layers.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `SECT_ID` | `string` | Upstream field `SECT_ID` (`VARCHAR`); no separate upstream field definition published. |
| `ST_NM` | `string` | Upstream field `ST_NM` (`VARCHAR`); no separate upstream field definition published. |
| `FROM_ST_NM` | `string` | Upstream field `FROM_ST_NM` (`VARCHAR`); no separate upstream field definition published. |
| `TO_ST_NM` | `string` | Upstream field `TO_ST_NM` (`VARCHAR`); no separate upstream field definition published. |
| `SRVC_CNTR_` | `string` | Upstream field `SRVC_CNTR_` (`VARCHAR`); no separate upstream field definition published. |
| `ST_STAT` | `string` | Upstream field `ST_STAT` (`VARCHAR`); no separate upstream field definition published. |
| `SECT_LNGTH_FT` | `double` | Upstream field `SECT_LNGTH_FT` (`DOUBLE`); no separate upstream field definition published. |
| `Shape.STLength()` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LINESTRING) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Assessing county road maintenance jurisdictions, surface classifications, and precinct road mileage outside San Antonio city limits.
- Pairing with City of San Antonio street centerlines and TxDOT state highways for countywide mobility analysis.

## Application Limitations & Inappropriate Uses

- Covers Bexar County Public Works road segments rather than municipal San Antonio streets or state-maintained TxDOT highways.
- Not intended for real-time turn-by-turn vehicle routing.

## Known Biases, Caveats & Data Preparation

- Published by Bexar County Public Works (`maps.bexar.org/arcgis/rest/services/PW/CountyRoads/MapServer/0`).

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County Public Works](https://www.bexar.org/1713/Public-Works)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
