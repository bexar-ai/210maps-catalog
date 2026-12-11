# IMP Street Projects (Lines)

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/imp-streets/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The Infrastructure Management Program (IMP) is a five-year rolling program which focuses on the maintenance of San Antonio’s Infrastructure. Service needs are identified city wide and are scheduled for street maintenance, alley maintenance, drainage maintenance, sidewalks, traffic signals, pavement markings and Advanced Transportation District (ATD) related projects.Street Maintenance ProgramThe goal of the Street Maintenance Program (SMP) is to provide a structured method for maintaining over 4,100 miles of streets. The SMP facilitates efficient and effective coordination and planning of required improvement projects using a combination of in-house and contract forces.

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-streets/imp-streets.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-streets/imp-streets.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-streets/imp-streets.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `SMPProjectID` | `integer` | Publisher field `SMPProjectID` (`INTEGER`); no separate upstream field definition published. |
| `SegmentCount` | `integer` | Segment Count (ArcGIS field `SegmentCount`). |
| `ProjectCategory` | `string` | Project Category (ArcGIS field `ProjectCategory`). |
| `ProjectType` | `integer` | Project Type (ArcGIS field `ProjectType`). |
| `CouncilDistrictList` | `string` | Council District List (ArcGIS field `CouncilDistrictList`). |
| `ProjectStreet` | `string` | Project Street (ArcGIS field `ProjectStreet`). |
| `StreetFrom` | `string` | From Street (ArcGIS field `StreetFrom`). |
| `StreetTo` | `string` | To Street (ArcGIS field `StreetTo`). |
| `FiscalYear` | `integer` | Fiscal Year (ArcGIS field `FiscalYear`). |
| `PBaseFail` | `integer` | % of Base Failures (ArcGIS field `PBaseFail`). |
| `FieldBasePave` | `double` | Additional % of Base Failures (ArcGIS field `FieldBasePave`). |
| `PFlatWork` | `double` | % of Flat Work (ArcGIS field `PFlatWork`). |
| `WeightedPCI` | `integer` | Weighted Pavement Condition Index (ArcGIS field `WeightedPCI`). |
| `Application` | `string` | Publisher field `Application` (`VARCHAR`); no separate upstream field definition published. |
| `Force` | `string` | Publisher field `Force` (`VARCHAR`); no separate upstream field definition published. |
| `EstTotalCost` | `double` | Estimated Total Cost (ArcGIS field `EstTotalCost`). |
| `Type` | `string` | Publisher field `Type` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectStatus` | `string` | Project Status (ArcGIS field `ProjectStatus`). |
| `ScheduleStart` | `double` | Schedule Start (ArcGIS field `ScheduleStart`). |
| `ScheduleFinish` | `double` | Schedule Finish (ArcGIS field `ScheduleFinish`). |
| `ActualStart` | `double` | Actual Start (ArcGIS field `ActualStart`). |
| `ActualFinish` | `double` | Actual Finish (ArcGIS field `ActualFinish`). |
| `ProjectManager` | `string` | Project Manager (ArcGIS field `ProjectManager`). |
| `Contact` | `string` | Publisher field `Contact` (`VARCHAR`); no separate upstream field definition published. |
| `Classification` | `integer` | Publisher field `Classification` (`INTEGER`); no separate upstream field definition published. |
| `INSIDE_X` | `double` | Publisher field `INSIDE_X` (`DOUBLE`); no separate upstream field definition published. |
| `INSIDE_Y` | `double` | Publisher field `INSIDE_Y` (`DOUBLE`); no separate upstream field definition published. |
| `CouncilDistrict` | `integer` | Council District (ArcGIS field `CouncilDistrict`). |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LineString) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking multi-year municipal bond and IMP capital improvement investments across San Antonio neighborhoods and Council Districts.
- Comparing planned street, alley, sidewalk, and drainage capital projects against pavement condition or equity indicators.

## Application Limitations & Inappropriate Uses

- Capital project footprints represent program planning scopes, not as-built engineering drawings, final contract awards, or live street-closure alerts.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/d19459afd6184bba923f44b86be41f3b_0](https://opendata-cosagis.opendata.arcgis.com/datasets/d19459afd6184bba923f44b86be41f3b_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
