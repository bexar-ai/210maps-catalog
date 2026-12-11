# SAPD SAFFE Zones

**[Open in data browser](https://210maps.com/#/public-safety/sapd-saffe-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The central core of SAPD's Community Policing activities is the SAFFE (San Antonio Fear Free Environment) Unit. First established in 1994-95 with 60 officers and supervisors, then enlarged in 1996 with an additional 40 officers, the SAFFE Unit consists of officers who focus on identifying, evaluating and resolving community crime problems with the cooperation and participation of community residents. SAFFE officers are assigned to specific areas or neighborhoods within the city, and work closely with both residents and the district patrol officers also assigned to those areas. SAFFE officers establish and maintain day-to-day interaction with residents and businesses within their assigned beats, in order to prevent crimes before they happen.

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-saffe-zones/sapd-saffe-zones.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-saffe-zones/sapd-saffe-zones.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-saffe-zones/sapd-saffe-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Service_Area` | `string` | Publisher field `Service_Area` (`VARCHAR`); no separate upstream field definition published. |
| `SAFFEZone` | `string` | Publisher field `SAFFEZone` (`VARCHAR`); no separate upstream field definition published. |
| `Districts` | `string` | Publisher field `Districts` (`VARCHAR`); no separate upstream field definition published. |
| `SqMiles` | `double` | Publisher field `SqMiles` (`DOUBLE`); no separate upstream field definition published. |
| `created_date` | `integer` | Publisher field `created_date` (`BIGINT`); no separate upstream field definition published. |
| `Website` | `string` | Publisher field `Website` (`VARCHAR`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Analyzing SAPD patrol districts, service areas, dispatch call volume, reported NIBRS Group A offenses, and arrest trends by ZIP code or patrol zone.

## Application Limitations & Inappropriate Uses

- Do not infer exact street-level crime locations from ZIP-level tables, and do not equate reported NIBRS Group A offenses or calls for service with total underlying victimization.

## Known Biases, Caveats & Data Preparation

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/e4f7e9b6d63448d2993245b8e3549bd0_0](https://opendata-cosagis.opendata.arcgis.com/datasets/e4f7e9b6d63448d2993245b8e3549bd0_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Police Department (SAPD)](https://www.sa.gov/Directory/Departments/SAPD) — Official SAPD homepage
