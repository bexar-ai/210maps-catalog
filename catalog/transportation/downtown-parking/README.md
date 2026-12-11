# Downtown Public Parking Facilities

**[Open in data browser](https://210maps.com/#/transportation/downtown-parking/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

City-operated downtown San Antonio public parking garages and surface lots from CoSA ArcGIS Online.

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:3857', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `FID` | `integer` | Feature identifier assigned by upstream GIS export. |
| `ObjectID_1` | `integer` | Publisher field `ObjectID_1` (`INTEGER`); no separate upstream field definition published. |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `Address` | `string` | Publisher field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `City` | `string` | Publisher field `City` (`VARCHAR`); no separate upstream field definition published. |
| `State` | `string` | Publisher field `State` (`VARCHAR`); no separate upstream field definition published. |
| `Zip` | `integer` | Publisher field `Zip` (`INTEGER`); no separate upstream field definition published. |
| `Link` | `string` | Publisher field `Link` (`VARCHAR`); no separate upstream field definition published. |
| `x` | `double` | Publisher field `x` (`DOUBLE`); no separate upstream field definition published. |
| `y` | `double` | Publisher field `y` (`DOUBLE`); no separate upstream field definition published. |
| `FID2` | `integer` | Publisher field `FID2` (`INTEGER`); no separate upstream field definition published. |
| `x2` | `double` | Publisher field `x2` (`DOUBLE`); no separate upstream field definition published. |
| `y2` | `double` | Publisher field `y2` (`DOUBLE`); no separate upstream field definition published. |
| `FID3` | `integer` | Publisher field `FID3` (`INTEGER`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:3857`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating sidewalk connectivity, bike facility gaps, pavement condition, traffic control assets, and Vision Zero severe injury corridors.
- Joining street and mobility assets with City Council Districts or equity census tracts for capital prioritization analysis.

## Application Limitations & Inappropriate Uses

- Do not treat GIS street centerlines, low-water crossing markers, or speed hump locations as real-time navigation, routing, or flood-closure alerts.

## Known Biases, Caveats & Data Preparation

- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Downtown_ParkingREV2/FeatureServer/0](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Downtown_ParkingREV2/FeatureServer/0)
- **Producer:** City of San Antonio Center City Development & Operations / CoSA GIS
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Streets & Sidewalks](https://www.sa.gov/Directory/Departments/PWD/Streets-Sidewalks) — Street repair, pothole, cool pavement, and sidewalk programs
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
- [Transportation Department](https://www.sa.gov/Directory/Departments/Transportation) — Multimodal transportation, bike network, Major Thoroughfare Plan, and Vision Zero
