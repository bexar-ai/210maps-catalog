# Bexar County Sheriff's Office (BCSO) Incidents — Rolling 30 Days

**[Open in data browser](https://210maps.com/#/public-safety/bcso-incidents-30d/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Rolling 30-day geocoded law enforcement incident locations reported by the Bexar County Sheriff's Office (`maps.bexar.org/.../BCSO/Incidents/MapServer/0`), covering unincorporated Bexar County areas outside SAPD municipal patrol jurisdiction.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `IncidentDate` | `string` | Upstream field `IncidentDate` (`VARCHAR`); no separate upstream field definition published. |
| `IncidentNumber` | `string` | Upstream field `IncidentNumber` (`VARCHAR`); no separate upstream field definition published. |
| `PriorityNumber` | `integer` | Upstream field `PriorityNumber` (`BIGINT`); no separate upstream field definition published. |
| `Problem` | `string` | Upstream field `Problem` (`VARCHAR`); no separate upstream field definition published. |
| `Division` | `string` | Upstream field `Division` (`VARCHAR`); no separate upstream field definition published. |
| `ResponseArea` | `string` | Upstream field `ResponseArea` (`VARCHAR`); no separate upstream field definition published. |
| `Latitude` | `double` | Upstream field `Latitude` (`DOUBLE`); no separate upstream field definition published. |
| `Longitude` | `double` | Upstream field `Longitude` (`DOUBLE`); no separate upstream field definition published. |
| `PrimaryUnit` | `string` | Upstream field `PrimaryUnit` (`VARCHAR`); no separate upstream field definition published. |
| `CallSource` | `string` | Upstream field `CallSource` (`VARCHAR`); no separate upstream field definition published. |
| `TimeFirstUnitAssigned` | `string` | Upstream field `TimeFirstUnitAssigned` (`VARCHAR`); no separate upstream field definition published. |
| `TimeFirstUnitEnroute` | `string` | Upstream field `TimeFirstUnitEnroute` (`VARCHAR`); no separate upstream field definition published. |
| `TimeFirstUnitArrived` | `string` | Upstream field `TimeFirstUnitArrived` (`VARCHAR`); no separate upstream field definition published. |
| `CallRcvdto1stAssgElapsed` | `string` | Upstream field `CallRcvdto1stAssgElapsed` (`VARCHAR`); no separate upstream field definition published. |
| `F1stAssgto1stArrvElapsed` | `string` | Upstream field `F1stAssgto1stArrvElapsed` (`VARCHAR`); no separate upstream field definition published. |
| `CallRcvdtoCallClosed` | `string` | Upstream field `CallRcvdtoCallClosed` (`VARCHAR`); no separate upstream field definition published. |
| `IncidentDate_Convert` | `integer` | Upstream field `IncidentDate_Convert` (`BIGINT`); no separate upstream field definition published. |
| `Year` | `integer` | Upstream field `Year` (`BIGINT`); no separate upstream field definition published. |
| `Month` | `integer` | Upstream field `Month` (`BIGINT`); no separate upstream field definition published. |
| `Comm` | `string` | Upstream field `Comm` (`VARCHAR`); no separate upstream field definition published. |
| `Hour` | `integer` | Upstream field `Hour` (`BIGINT`); no separate upstream field definition published. |
| `Weekday` | `integer` | Upstream field `Weekday` (`BIGINT`); no separate upstream field definition published. |
| `Shift` | `string` | Upstream field `Shift` (`VARCHAR`); no separate upstream field definition published. |
| `Rcvdto1stAssgNum` | `double` | Upstream field `Rcvdto1stAssgNum` (`DOUBLE`); no separate upstream field definition published. |
| `F1stAssgto1stArrvNum` | `double` | Upstream field `F1stAssgto1stArrvNum` (`DOUBLE`); no separate upstream field definition published. |
| `Rcvdto1stArrvNum` | `double` | Upstream field `Rcvdto1stArrvNum` (`DOUBLE`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Extending public safety incident visibility into unincorporated Bexar County communities outside San Antonio city limits.
- Comparing sheriff incident types and temporal patterns across Bexar County Commissioner precincts.

## Application Limitations & Inappropriate Uses

- Represents a rolling 30-day snapshot as of the mirror sync timestamp rather than a multi-year longitudinal crime dataset.
- Initial incident dispatch classifications may change upon investigation; do not attribute points to specific private individuals.

## Known Biases, Caveats & Data Preparation

- Mirrored from Bexar County's public `BCSO/Incidents/MapServer/0` service.

## Official References & Provenance

- **Authoritative source page:** [https://www.bexar.org/720/Sheriff](https://www.bexar.org/720/Sheriff)
- **Producer:** [Bexar County Sheriff's Office (BCSO) / Bexar County GIS](https://www.bexar.org/720/Sheriff)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
