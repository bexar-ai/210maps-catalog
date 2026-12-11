# Traffic Speed Humps

**[Open in data browser](https://210maps.com/#/transportation/traffic-speed-humps/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This feature class identifies all the Speed Humps (or speed breakers) are the common name for a family of traffic calming devices that use vertical deflection to slow motor-vehicle traffic in order to improve safety conditions. Variations include the speed bump, speed cushion, and speed table that are within the city of San Antonio, and Extraterritorial jurisdiction (ETJ) of the city of San Antonio, TX.

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/traffic-speed-humps/traffic-speed-humps.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/traffic-speed-humps/traffic-speed-humps.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/traffic-speed-humps/traffic-speed-humps.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `SH_CartID` | `string` | Publisher field `SH_CartID` (`VARCHAR`); no separate upstream field definition published. |
| `MaterialType` | `string` | Coded values (4): `Asphalt`=Asphalt, `Plastic`=Plastic, `Recycled Rubber`=Recycled Rubber, `Rubber`=Rubber. |
| `Quantity` | `integer` | Publisher field `Quantity` (`INTEGER`); no separate upstream field definition published. |
| `Condition` | `string` | Coded values (7): `Excellent`=Excellent, `Good`=Good, `Fair`=Fair, `Poor`=Poor, `Failed`=Failed, `TBD`=TBD (+1 more in AGENTS.md). |
| `MSAG_Name` | `string` | Publisher field `MSAG_Name` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `Jurisdiction` | `string` | Coded values (47): `Alamo Heights`=Alamo Heights, `Balcones Heights`=Balcones Heights, `Bexar County`=Bexar County, `Boerne`=Boerne, `Bulverde`=Bulverde, `Camp Bullis`=Camp Bullis (+41 more in AGENTS.md). |
| `District` | `integer` | Valid numeric range: 0 to 10. |
| `MaintenanceResponsibility` | `string` | Publisher field `MaintenanceResponsibility` (`VARCHAR`); no separate upstream field definition published. |
| `Status` | `string` | Publisher field `Status` (`VARCHAR`); no separate upstream field definition published. |
| `Comments` | `string` | Publisher field `Comments` (`VARCHAR`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating sidewalk connectivity, bike facility gaps, pavement condition, traffic control assets, and Vision Zero severe injury corridors.
- Joining street and mobility assets with City Council Districts or equity census tracts for capital prioritization analysis.

## Application Limitations & Inappropriate Uses

- Do not treat GIS street centerlines, low-water crossing markers, or speed hump locations as real-time navigation, routing, or flood-closure alerts.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/827a1513da6b491eb780d95d301ad542_0](https://opendata-cosagis.opendata.arcgis.com/datasets/827a1513da6b491eb780d95d301ad542_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Streets & Sidewalks](https://www.sa.gov/Directory/Departments/PWD/Streets-Sidewalks) — Street repair, pothole, cool pavement, and sidewalk programs
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
- [Transportation Department](https://www.sa.gov/Directory/Departments/Transportation) — Multimodal transportation, bike network, Major Thoroughfare Plan, and Vision Zero
