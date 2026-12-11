# CoSA Sidewalks

**[Open in data browser](https://210maps.com/#/transportation/cosa-sidewalks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The purpose of the PW Sidewalk data is for inventory of Sidewalks that are maintained within the City of San Antonio.

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/cosa-sidewalks/cosa-sidewalks.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/cosa-sidewalks/cosa-sidewalks.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/cosa-sidewalks/cosa-sidewalks.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `SW_CartID` | `string` | Publisher field `SW_CartID` (`VARCHAR`); no separate upstream field definition published. |
| `SidewalkType` | `string` | Publisher field `SidewalkType` (`VARCHAR`); no separate upstream field definition published. |
| `Width` | `double` | Publisher field `Width` (`DOUBLE`); no separate upstream field definition published. |
| `Condition` | `string` | Publisher field `Condition` (`VARCHAR`); no separate upstream field definition published. |
| `MSAG_Name` | `string` | Publisher field `MSAG_Name` (`VARCHAR`); no separate upstream field definition published. |
| `SideOfPavement` | `string` | Publisher field `SideOfPavement` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `InstallDate` | `integer` | Publisher field `InstallDate` (`BIGINT`); no separate upstream field definition published. |
| `MaterialType` | `string` | Publisher field `MaterialType` (`VARCHAR`); no separate upstream field definition published. |
| `Jurisdiction` | `string` | Publisher field `Jurisdiction` (`VARCHAR`); no separate upstream field definition published. |
| `District` | `integer` | Publisher field `District` (`INTEGER`); no separate upstream field definition published. |
| `Owner` | `string` | Publisher field `Owner` (`VARCHAR`); no separate upstream field definition published. |
| `Comments` | `string` | Publisher field `Comments` (`VARCHAR`); no separate upstream field definition published. |
| `FromStreet` | `string` | Publisher field `FromStreet` (`VARCHAR`); no separate upstream field definition published. |
| `ToStreet` | `string` | Publisher field `ToStreet` (`VARCHAR`); no separate upstream field definition published. |
| `LengthFeet` | `double` | Publisher field `LengthFeet` (`DOUBLE`); no separate upstream field definition published. |
| `MaintenanceResponsibility` | `string` | Publisher field `MaintenanceResponsibility` (`VARCHAR`); no separate upstream field definition published. |
| `Status` | `string` | Publisher field `Status` (`VARCHAR`); no separate upstream field definition published. |
| `SidewalkScore` | `double` | Publisher field `SidewalkScore` (`DOUBLE`); no separate upstream field definition published. |
| `VendorID` | `string` | Publisher field `VendorID` (`VARCHAR`); no separate upstream field definition published. |
| `Stage` | `string` | Publisher field `Stage` (`VARCHAR`); no separate upstream field definition published. |
| `GoogleMapView` | `string` | Publisher field `GoogleMapView` (`VARCHAR`); no separate upstream field definition published. |
| `CrossSlopeIndex` | `double` | Publisher field `CrossSlopeIndex` (`DOUBLE`); no separate upstream field definition published. |
| `VerticalDisplacementIndex` | `double` | Publisher field `VerticalDisplacementIndex` (`DOUBLE`); no separate upstream field definition published. |
| `HorizontalDiscontinuityIndex` | `double` | Publisher field `HorizontalDiscontinuityIndex` (`DOUBLE`); no separate upstream field definition published. |
| `HorizontalObstructionIndex` | `double` | Publisher field `HorizontalObstructionIndex` (`DOUBLE`); no separate upstream field definition published. |
| `VerticalObstructionIndex` | `double` | Publisher field `VerticalObstructionIndex` (`DOUBLE`); no separate upstream field definition published. |
| `SidewalkConditionIndex` | `double` | Publisher field `SidewalkConditionIndex` (`DOUBLE`); no separate upstream field definition published. |
| `SidewalkUtilityIndex` | `double` | Publisher field `SidewalkUtilityIndex` (`DOUBLE`); no separate upstream field definition published. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LineString) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating sidewalk connectivity, bike facility gaps, pavement condition, traffic control assets, and Vision Zero severe injury corridors.
- Joining street and mobility assets with City Council Districts or equity census tracts for capital prioritization analysis.

## Application Limitations & Inappropriate Uses

- Do not treat GIS street centerlines, low-water crossing markers, or speed hump locations as real-time navigation, routing, or flood-closure alerts.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/15ee38a697814ccb94395e1e631e3482_1](https://opendata-cosagis.opendata.arcgis.com/datasets/15ee38a697814ccb94395e1e631e3482_1)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Streets & Sidewalks](https://www.sa.gov/Directory/Departments/PWD/Streets-Sidewalks) — Street repair, pothole, cool pavement, and sidewalk programs
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
- [Transportation Department](https://www.sa.gov/Directory/Departments/Transportation) — Multimodal transportation, bike network, Major Thoroughfare Plan, and Vision Zero
