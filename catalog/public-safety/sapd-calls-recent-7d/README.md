# SAPD Calls for Service — Rolling 7-Day Geocoded Points

**[Open in data browser](https://210maps.com/#/public-safety/sapd-calls-recent-7d/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Rolling 7-day snapshot of geocoded San Antonio Police Department (SAPD) calls for service from CoSA's public ArcGIS Online FeatureServer (`CFS_SAPD_7Days`). Unlike the multi-year ZIP-only tabular `sapd-calls-for-service` archive, this layer provides block-level point coordinates for recent police dispatch activity.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `CADID` | `integer` | Upstream field `CADID` (`INTEGER`); no separate upstream field definition published. |
| `ResponseDate` | `integer` | Upstream field `ResponseDate` (`BIGINT`); no separate upstream field definition published. |
| `IncidentNumber` | `string` | Upstream field `IncidentNumber` (`VARCHAR`); no separate upstream field definition published. |
| `Category` | `string` | Upstream field `Category` (`VARCHAR`); no separate upstream field definition published. |
| `Color` | `string` | Upstream field `Color` (`VARCHAR`); no separate upstream field definition published. |
| `ProblemType` | `string` | Upstream field `ProblemType` (`VARCHAR`); no separate upstream field definition published. |
| `ResponseDateText` | `string` | Upstream field `ResponseDateText` (`VARCHAR`); no separate upstream field definition published. |
| `Address` | `string` | Upstream field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `Zipcode` | `string` | Upstream field `Zipcode` (`VARCHAR`); no separate upstream field definition published. |
| `Substation` | `string` | Upstream field `Substation` (`VARCHAR`); no separate upstream field definition published. |
| `PatrolDistrict` | `string` | Upstream field `PatrolDistrict` (`VARCHAR`); no separate upstream field definition published. |
| `LAT` | `double` | Upstream field `LAT` (`DOUBLE`); no separate upstream field definition published. |
| `LON` | `double` | Upstream field `LON` (`DOUBLE`); no separate upstream field definition published. |
| `URL` | `string` | Upstream field `URL` (`VARCHAR`); no separate upstream field definition published. |
| `About` | `string` | Upstream field `About` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Visualizing recent spatial patterns of police dispatch calls, priority categories, and response neighborhoods across San Antonio.
- Supporting address-level civic briefings alongside multi-year ZIP-level SAPD offense and calls archives.

## Application Limitations & Inappropriate Uses

- Represents a rolling 7-day snapshot at the time of mirror sync, not a complete historical crime series; call types reflect initial dispatch coding rather than verified criminal offenses.
- Coordinates are generalized/block-level dispatch locations; do not attribute calls to specific private residences or individuals.

## Known Biases, Caveats & Data Preparation

- Mirrored from CoSA's public `CFS_SAPD_7Days` FeatureServer (`services.arcgis.com/g1fRTDLeMgspWrYp`). Any sensitive phone/caller columns if ever added upstream are stripped during ingestion.

## Official References & Provenance

- **Authoritative source page:** [https://www.sa.gov/Directory/Departments/SAPD/Transparency-Open-Data](https://www.sa.gov/Directory/Departments/SAPD/Transparency-Open-Data)
- **Producer:** [San Antonio Police Department (SAPD) / CoSA GIS](https://www.sa.gov/Directory/Departments/SAPD)
- **License / Terms:** `other` ([City of San Antonio Privacy Policy, GIS Disclaimer, and Terms](https://www.sa.gov/Disclaimer))
