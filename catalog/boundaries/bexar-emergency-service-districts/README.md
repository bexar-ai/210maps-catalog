# Bexar County Emergency Services Districts (ESDs)

**[Open in data browser](https://210maps.com/#/boundaries/bexar-emergency-service-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Legal boundary polygons for Bexar County's 12 Emergency Services Districts (ESDs), which provide fire protection and emergency medical services across unincorporated Bexar County outside the City of San Antonio Fire Department (SAFD) service area.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-emergency-service-districts/bexar-emergency-service-districts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-emergency-service-districts/bexar-emergency-service-districts.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-emergency-service-districts/bexar-emergency-service-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `NAME` | `string` | Upstream field `NAME` (`VARCHAR`); no separate upstream field definition published. |
| `Shape.STArea()` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape.STLength()` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (MULTIPOLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Identifying fire and EMS taxing jurisdictions in unincorporated Bexar County outside San Antonio city limits.
- Complementing SAFD Areas of Responsibility for complete countywide emergency service coverage.

## Application Limitations & Inappropriate Uses

- Legal ESD taxing boundaries may differ slightly from mutual-aid operational dispatch response zones (`OEM/ESD/MapServer/0`).

## Known Biases, Caveats & Data Preparation

- Published by Bexar County Office of Emergency Management (`OEM/ESD/MapServer/1`).

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/datasets/9eda78a0758747c48bc20d7516088e7d_1](https://gis-bexar.opendata.arcgis.com/datasets/9eda78a0758747c48bc20d7516088e7d_1)
- **Producer:** [Bexar County Office of Emergency Management / Bexar County GIS](https://www.bexar.org/694/Emergency-Management)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
