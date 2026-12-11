# IMP Sidewalk Projects (Lines)

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/imp-sidewalks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The Infrastructure Management Program (IMP) is a five-year rolling program which focuses on the maintenance of San Antonio’s Infrastructure. Service needs are identified city wide and are scheduled for street maintenance, alley maintenance, drainage maintenance, sidewalks, traffic signals, pavement markings and Advanced Transportation District (ATD) related projects.Sidewalks ProgramThe goal of the Sidewalk Program is to enhance the connectivity and usability of the sidewalk network through the construction of sidewalks where gaps exist, and the repair of existing sidewalk sections that are deemed hazardous to pedestrians. Sidewalk projects are constructed annually throughout the city to help make San Antonio a more "pedestrian friendly" community for citizens.

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-sidewalks/imp-sidewalks.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-sidewalks/imp-sidewalks.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-sidewalks/imp-sidewalks.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `SwProjectID` | `integer` | Publisher field `SwProjectID` (`INTEGER`); no separate upstream field definition published. |
| `SegmentCount` | `integer` | Segment Count (ArcGIS field `SegmentCount`). |
| `ProjectCategory` | `string` | Project Category (ArcGIS field `ProjectCategory`). |
| `CouncilDistrict` | `integer` | Council District (ArcGIS field `CouncilDistrict`). |
| `ProjectStreet` | `string` | Project Street (ArcGIS field `ProjectStreet`). |
| `FromStreet` | `string` | From Street (ArcGIS field `FromStreet`). |
| `ToStreet` | `string` | To Street (ArcGIS field `ToStreet`). |
| `SideOfStreet` | `string` | Side of Street (ArcGIS field `SideOfStreet`). |
| `EstTotalCost` | `double` | Estimated Total Cost (ArcGIS field `EstTotalCost`). |
| `FiscalYear` | `integer` | Fiscal Year (ArcGIS field `FiscalYear`). |
| `Score` | `double` | Publisher field `Score` (`DOUBLE`); no separate upstream field definition published. |
| `ScheduleStart` | `double` | Schedule Start (ArcGIS field `ScheduleStart`). |
| `ScheduleFinish` | `double` | Schedule Finish (ArcGIS field `ScheduleFinish`). |
| `ActualStart` | `double` | Actual Start (ArcGIS field `ActualStart`). |
| `ActualFinish` | `double` | Actual Finish (ArcGIS field `ActualFinish`). |
| `PercentComplete` | `double` | Percent Complete (ArcGIS field `PercentComplete`). |
| `ProjectType` | `string` | Project Type (ArcGIS field `ProjectType`). |
| `ProjectManager` | `string` | Project Manager (ArcGIS field `ProjectManager`). |
| `Contact` | `string` | Publisher field `Contact` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectLength` | `double` | Project Length (ArcGIS field `ProjectLength`). |
| `SidewalkInstalledFeet` | `double` | Sidewalk Installed (ft) (ArcGIS field `SidewalkInstalledFeet`). |
| `ProjectStatus` | `string` | Project Status (ArcGIS field `ProjectStatus`). |
| `Classification` | `integer` | Publisher field `Classification` (`INTEGER`); no separate upstream field definition published. |
| `INSIDE_X` | `double` | Publisher field `INSIDE_X` (`DOUBLE`); no separate upstream field definition published. |
| `INSIDE_Y` | `double` | Publisher field `INSIDE_Y` (`DOUBLE`); no separate upstream field definition published. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/47ee59d8707c42a29e6d351a097160c5_0](https://opendata-cosagis.opendata.arcgis.com/datasets/47ee59d8707c42a29e6d351a097160c5_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
