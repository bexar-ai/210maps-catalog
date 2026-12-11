# Bond Project Lines

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/bond-project-lines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

City of San Antonio Capital Improvements Program project data (spatial).

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-lines/bond-project-lines.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-lines/bond-project-lines.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-lines/bond-project-lines.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `SAPNo` | `string` | Publisher field `SAPNo` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectScope` | `string` | Publisher field `ProjectScope` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectStatus` | `string` | Publisher field `ProjectStatus` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectManager` | `string` | Publisher field `ProjectManager` (`VARCHAR`); no separate upstream field definition published. |
| `CapitalProjectsOfficer` | `string` | Publisher field `CapitalProjectsOfficer` (`VARCHAR`); no separate upstream field definition published. |
| `ManagingDivision` | `string` | Publisher field `ManagingDivision` (`VARCHAR`); no separate upstream field definition published. |
| `ManagingDept` | `string` | Publisher field `ManagingDept` (`VARCHAR`); no separate upstream field definition published. |
| `BenefittingDept` | `string` | Publisher field `BenefittingDept` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectAuthorization` | `string` | Publisher field `ProjectAuthorization` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectProgram` | `string` | Publisher field `ProjectProgram` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectFunction` | `string` | Publisher field `ProjectFunction` (`VARCHAR`); no separate upstream field definition published. |
| `Consultant` | `string` | Publisher field `Consultant` (`VARCHAR`); no separate upstream field definition published. |
| `Contractor` | `string` | Publisher field `Contractor` (`VARCHAR`); no separate upstream field definition published. |
| `EstimatedProjectAdvertisement` | `string` | Publisher field `EstimatedProjectAdvertisement` (`VARCHAR`); no separate upstream field definition published. |
| `EstimatedConstructionStart` | `string` | Publisher field `EstimatedConstructionStart` (`VARCHAR`); no separate upstream field definition published. |
| `EstimatedProjectCompletion` | `string` | Publisher field `EstimatedProjectCompletion` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectBudget` | `string` | Publisher field `ProjectBudget` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectAppropriations` | `string` | Publisher field `ProjectAppropriations` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectExpenditures` | `string` | Publisher field `ProjectExpenditures` (`VARCHAR`); no separate upstream field definition published. |
| `QuadSheet` | `string` | Publisher field `QuadSheet` (`VARCHAR`); no separate upstream field definition published. |
| `INSIDE_X` | `integer` | Publisher field `INSIDE_X` (`INTEGER`); no separate upstream field definition published. |
| `INSIDE_Y` | `integer` | Publisher field `INSIDE_Y` (`INTEGER`); no separate upstream field definition published. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/af12631caf994961b6cb885b4edbb75f_3](https://opendata-cosagis.opendata.arcgis.com/datasets/af12631caf994961b6cb885b4edbb75f_3)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
