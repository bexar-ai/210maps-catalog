# Bond Projects (Current Lines)

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/bond-project-line/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

City of San Antonio Capital Improvements Program project data (spatial).

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-line/bond-project-line.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-line/bond-project-line.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-line/bond-project-line.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Project_No` | `string` | Project No (ArcGIS field `Project_No`). |
| `Project_Name` | `string` | Project Name (ArcGIS field `Project_Name`). |
| `Proposition` | `string` | Publisher field `Proposition` (`VARCHAR`); no separate upstream field definition published. |
| `Phase` | `string` | Publisher field `Phase` (`VARCHAR`); no separate upstream field definition published. |
| `Current_Status` | `string` | Current Status (ArcGIS field `Current_Status`). |
| `Council_District` | `string` | Council District (ArcGIS field `Council_District`). |
| `Construction_Start_Date` | `string` | Construction Start Date (ArcGIS field `Construction_Start_Date`). |
| `Construction_End_Date` | `string` | Construction End Date (ArcGIS field `Construction_End_Date`). |
| `Design_Start` | `string` | Design Start (ArcGIS field `Design_Start`). |
| `Design_End` | `string` | Design End (ArcGIS field `Design_End`). |
| `Project_Comments` | `string` | Project Comments (ArcGIS field `Project_Comments`). |
| `Project_Manager` | `string` | Project Manager (ArcGIS field `Project_Manager`). |
| `CPO` | `string` | Publisher field `CPO` (`VARCHAR`); no separate upstream field definition published. |
| `Total_Budget` | `double` | Total Budget (ArcGIS field `Total_Budget`). |
| `Total_Expenditures` | `double` | Total Expenditures (ArcGIS field `Total_Expenditures`). |
| `Quadlinks` | `string` | Publisher field `Quadlinks` (`VARCHAR`); no separate upstream field definition published. |
| `Scope` | `string` | Publisher field `Scope` (`VARCHAR`); no separate upstream field definition published. |
| `Bond_Year` | `integer` | Publisher field `Bond_Year` (`INTEGER`); no separate upstream field definition published. |
| `Bond_Budget` | `integer` | Bond Budget (ArcGIS field `Bond_Budget`). |
| `Bond_Expenditures` | `double` | Bond Expenditures (ArcGIS field `Bond_Expenditures`). |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/f2da4bdbdfdf4bab876fae1848f1ea12_0](https://opendata-cosagis.opendata.arcgis.com/datasets/f2da4bdbdfdf4bab876fae1848f1ea12_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
