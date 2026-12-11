# Bexar County ZIP Code Areas

**[Open in data browser](https://210maps.com/#/boundaries/bexar-zip-codes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Dedicated postal ZIP code polygon boundaries across Bexar County and the surrounding San Antonio metro area maintained by Bexar County GIS. Provides clean postal boundary geometry (`ZIP`, `PO_NAME`, `SQMI`) for joining ZIP-indexed datasets such as SAPD offenses, SAFD inspections, and business counts.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `PO_NAME` | `string` | Upstream field `PO_NAME` (`VARCHAR`); no separate upstream field definition published. |
| `STATE` | `string` | Upstream field `STATE` (`VARCHAR`); no separate upstream field definition published. |
| `SQMI` | `double` | Upstream field `SQMI` (`DOUBLE`); no separate upstream field definition published. |
| `ZIP` | `string` | Upstream field `ZIP` (`VARCHAR`); no separate upstream field definition published. |
| `Lng` | `string` | Upstream field `Lng` (`VARCHAR`); no separate upstream field definition published. |
| `Lat` | `string` | Upstream field `Lat` (`VARCHAR`); no separate upstream field definition published. |
| `Shape.STArea()` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape.STLength()` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Joining non-spatial ZIP-indexed tables (`sapd-offenses`, `sapd-calls-for-service`, `safd-inspections`, `business-by-zip-code`) for choropleth mapping.
- Resolving postal ZIP codes in address and neighborhood lookups.

## Application Limitations & Inappropriate Uses

- USPS ZIP codes represent mail-delivery routes rather than exact administrative areas; boundary polygons are generalized GIS approximations.
- PO Box-only ZIP codes and unique facility ZIPs may not appear as area polygons.

## Known Biases, Caveats & Data Preparation

- Native Bexar County GIS polygons stored in `EPSG:2278` (NAD83 / Texas South Central, US survey feet).

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/datasets/371a6327cac044578db04e9ed0148b56_0](https://gis-bexar.opendata.arcgis.com/datasets/371a6327cac044578db04e9ed0148b56_0)
- **Producer:** [Bexar County GIS](https://gis-bexar.opendata.arcgis.com/)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
