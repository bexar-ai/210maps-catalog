# Stormwater Inlets

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/storm-inlets/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a geographical point dataset depicting the Inlet location and infrastructure within San Antonio, Texas.

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-inlets/storm-inlets.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-inlets/storm-inlets.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-inlets/storm-inlets.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `IN_CartID` | `string` | Publisher field `IN_CartID` (`VARCHAR`); no separate upstream field definition published. |
| `InletType` | `string` | Coded values (6): `Curb`=Curb, `Drop`=Drop, `Grate`=Grate, `Combination`=Combination, `Slot`=Slot, `Other`=Other. |
| `Width_Feet` | `double` | Publisher field `Width_Feet` (`DOUBLE`); no separate upstream field definition published. |
| `Height_Feet` | `double` | Publisher field `Height_Feet` (`DOUBLE`); no separate upstream field definition published. |
| `Length_Feet` | `double` | Publisher field `Length_Feet` (`DOUBLE`); no separate upstream field definition published. |
| `RimToInvert_Feet` | `double` | Publisher field `RimToInvert_Feet` (`DOUBLE`); no separate upstream field definition published. |
| `Material` | `string` | Coded values (10): `Cast Iron`=Cast Iron, `Concrete`=Concrete, `Ductile Iron`=Ductile Iron, `Galvanized Steel`=Galvanized Steel, `Gray Cast Iron`=Gray Cast Iron, `Metal`=Metal (+4 more in AGENTS.md). |
| `InletExtentions` | `string` | Publisher field `InletExtentions` (`VARCHAR`); no separate upstream field definition published. |
| `DebrisProtectionUnits` | `integer` | Publisher field `DebrisProtectionUnits` (`INTEGER`); no separate upstream field definition published. |
| `PipeProtectionScreens` | `integer` | Publisher field `PipeProtectionScreens` (`INTEGER`); no separate upstream field definition published. |
| `Condition` | `string` | Coded values (6): `Excellent`=Excellent, `Good`=Good, `Fair`=Fair, `Poor`=Poor, `Failed`=Failed, `TBD`=TBD. |
| `MSAG_Name` | `string` | Publisher field `MSAG_Name` (`VARCHAR`); no separate upstream field definition published. |
| `YearConstructed` | `string` | Publisher field `YearConstructed` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `Jurisdiction` | `string` | Coded values (54): `Alamo Heights`=Alamo Heights, `Atascosa County`=Atascosa County, `Balcones Heights`=Balcones Heights, `Bandera County`=Bandera County, `Bexar County`=Bexar County, `Boerne`=Boerne (+48 more in AGENTS.md). |
| `District` | `integer` | Valid numeric range: 0 to 10. |
| `Comments` | `string` | Publisher field `Comments` (`VARCHAR`); no separate upstream field definition published. |
| `MaintenanceResponsibility` | `string` | Publisher field `MaintenanceResponsibility` (`VARCHAR`); no separate upstream field definition published. |
| `Status` | `string` | Publisher field `Status` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping stormwater inlets, underground pipes, channels, manholes, outfalls, and detention/LID zones across San Antonio watersheds.
- Screening drainage infrastructure density alongside NOAA Atlas 14 precipitation areas and capital drainage projects.

## Application Limitations & Inappropriate Uses

- Do not use GIS stormwater asset locations as engineering-grade utility locates (call Texas 811 before digging) or as regulatory FEMA Flood Insurance Rate Maps (FIRMs).

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/4911a181021b4209afa59195ef2f8022_0](https://opendata-cosagis.opendata.arcgis.com/datasets/4911a181021b4209afa59195ef2f8022_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
