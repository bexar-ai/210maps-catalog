# Stormwater Manholes

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/manholes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Manholes.

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `MH_CartID` | `string` | Publisher field `MH_CartID` (`VARCHAR`); no separate upstream field definition published. |
| `CoverSize` | `string` | Coded values (29): `0`=0, `16.5`=16.5, `18`=18, `18.125`=18.125, `18.5`=18.5, `19`=19 (+23 more in AGENTS.md). |
| `LocationType` | `string` | Coded values (3): `Main Access`=Main Access, `Inlet Access`=Inlet Access, `Node`=Node. |
| `InvertElevation` | `double` | Publisher field `InvertElevation` (`DOUBLE`); no separate upstream field definition published. |
| `RimToInvert` | `double` | Publisher field `RimToInvert` (`DOUBLE`); no separate upstream field definition published. |
| `RiserHeight` | `double` | Publisher field `RiserHeight` (`DOUBLE`); no separate upstream field definition published. |
| `RiserMaterial` | `string` | Coded values (4): `Brick`=Brick, `Poured`=Poured, `Precast`=Precast, `Unknown`=Unknown. |
| `JunctionBoxSize` | `string` | Publisher field `JunctionBoxSize` (`VARCHAR`); no separate upstream field definition published. |
| `CoverType` | `string` | Coded values (4): `Bolted`=Bolted, `Gasketed`=Gasketed, `Solid`=Solid, `Vented`=Vented. |
| `SurfaceType` | `string` | Coded values (6): `Asphalt`=Asphalt, `Concrete Collar`=Concrete Collar, `Gravel`=Gravel, `Concrete_Pavement`=Concrete_Pavement, `Dirt_Grass`=Dirt_Grass, `Brick`=Brick. |
| `MSAG_Name` | `string` | Publisher field `MSAG_Name` (`VARCHAR`); no separate upstream field definition published. |
| `YearConstructed` | `string` | Publisher field `YearConstructed` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `Jurisdiction` | `string` | Jurisdiction
Jurisdiction (ArcGIS field `Jurisdiction`). Coded values (54): `Alamo Heights`=Alamo Heights, `Atascosa County`=Atascosa County, `Balcones Heights`=Balcones Heights, `Bandera County`=Bandera County, `Bexar County`=Bexar County, `Boerne`=Boerne (+48 more in AGENTS.md). |
| `District` | `integer` | Valid numeric range: 0 to 10. |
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
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/74b1198f01734d9a946300774db87740_0](https://opendata-cosagis.opendata.arcgis.com/datasets/74b1198f01734d9a946300774db87740_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
