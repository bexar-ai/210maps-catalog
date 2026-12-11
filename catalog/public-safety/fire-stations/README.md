# San Antonio Fire Stations

**[Open in data browser](https://210maps.com/#/public-safety/fire-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Locations of San Antonio Fire Department (SAFD) fire stations across San Antonio, published on CoSA ArcGIS Online.

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:3857', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `Address` | `string` | Publisher field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `City` | `string` | Publisher field `City` (`VARCHAR`); no separate upstream field definition published. |
| `State` | `string` | Publisher field `State` (`VARCHAR`); no separate upstream field definition published. |
| `Zip` | `integer` | Publisher field `Zip` (`INTEGER`); no separate upstream field definition published. |
| `LAT` | `double` | Latitude (ArcGIS field `LAT`). |
| `LON` | `double` | Longitude (ArcGIS field `LON`). |
| `BATTALION` | `integer` | Publisher field `BATTALION` (`INTEGER`); no separate upstream field definition published. |
| `District` | `integer` | Publisher field `District` (`INTEGER`); no separate upstream field definition published. |
| `CouncilPerson` | `string` | Council Person (ArcGIS field `CouncilPerson`). |
| `ObjectId` | `integer` | ArcGIS internal sequential object identifier. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:3857`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Analyzing SAFD emergency response volume, fire station coverage, inspection workload, and arson investigations by Council District or ZIP code.

## Application Limitations & Inappropriate Uses

- Do not treat static GIS response areas as real-time apparatus dispatch boundaries, and filter SAFD's `0` sentinel ZIP code before joining to Texas ZIP polygons.

## Known Biases, Caveats & Data Preparation

- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Fire_Stations/FeatureServer/0](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Fire_Stations/FeatureServer/0)
- **Producer:** San Antonio Fire Department / CoSA GIS
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Fire Department (SAFD)](https://www.sa.gov/Directory/Departments/SAFD) — Official SAFD homepage
