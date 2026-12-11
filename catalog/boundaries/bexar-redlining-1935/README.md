# San Antonio Historic 1935 HOLC Redlining & Racial Concentration Map

**[Open in data browser](https://210maps.com/#/boundaries/bexar-redlining-1935/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Digitized 1935 Home Owners' Loan Corporation (HOLC) racial concentration and redlining polygons in central, East Side, and West Side San Antonio published by Bexar County GIS (`HOLC_Redling_Maps___1935`). Documents historical 1935 federal residential security mapping that systematically restricted mortgage lending in Black and Mexican-American neighborhoods.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-redlining-1935/bexar-redlining-1935.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-redlining-1935/bexar-redlining-1935.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-redlining-1935/bexar-redlining-1935.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Year` | `integer` | Historical map year (`1935`). |
| `Race` | `string` | Verbatim 1935 HOLC racial concentration label digitized from archival maps by Bexar County GIS (`Negro` or `Mexican`). Retained verbatim for historical fidelity. |
| `SHAPE__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `SHAPE__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `area_sq_miles` | `double` | Polygon area in square miles computed in `EPSG:2278` (Texas South Central feet). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Comparing 1935 historical redlining footprints against modern San Antonio equity tracts, urban heat islands, tree canopy, property values, and historic Green Book sites (`bexar-green-book-sites`).
- Supporting urban history research, civic journalism, and spatial equity education in San Antonio.

## Application Limitations & Inappropriate Uses

- Contains the 6 digitized 1935 HOLC racial concentration polygons published by Bexar County GIS rather than a full four-grade (A–D) Residential Security Map.
- Static archival digitization from 1935 maps; boundaries are generalized relative to modern parcel lines.

## Known Biases, Caveats & Data Preparation

- Mirrored from Bexar County GIS (`Racial_Changes_in_San_Antonio_WFL1/FeatureServer/3`, `HOLC_Redling_Maps___1935`) in `EPSG:4326`.
- Historical 1935 classification strings (`Negro`, `Mexican`) in the `Race` column are preserved verbatim as primary-source archival terminology.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County GIS / Bexar County Heritage & Parks](https://gis-bexar.opendata.arcgis.com/)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
