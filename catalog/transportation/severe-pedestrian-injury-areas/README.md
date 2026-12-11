# Vision Zero Severe Pedestrian Injury Areas

**[Open in data browser](https://210maps.com/#/transportation/severe-pedestrian-injury-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Severe Pedestrian injury crashes occurred on San Antonio roadways. One may think that these crashes would appear to be random, however, upon initial analysis, this is not the case. The City of San Antonio Public Works (PW) Department, as part of Vision Zero, initiated this study to identify locations with high concentrations of severe pedestrian injuries.Established the goal of eliminating all traffic deaths and serious injuries.This data supports Vision Zero by identifying areas of concern for future study or safety improvement.

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/severe-pedestrian-injury-areas/severe-pedestrian-injury-areas.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/severe-pedestrian-injury-areas/severe-pedestrian-injury-areas.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/severe-pedestrian-injury-areas/severe-pedestrian-injury-areas.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `CorridorID` | `integer` | Publisher field `CorridorID` (`INTEGER`); no separate upstream field definition published. |
| `StreetName` | `string` | Publisher field `StreetName` (`VARCHAR`); no separate upstream field definition published. |
| `FromStreet` | `string` | Publisher field `FromStreet` (`VARCHAR`); no separate upstream field definition published. |
| `ToStreet` | `string` | Publisher field `ToStreet` (`VARCHAR`); no separate upstream field definition published. |
| `Incapacitated_Injuries` | `integer` | Publisher field `Incapacitated_Injuries` (`INTEGER`); no separate upstream field definition published. |
| `Fatal_Injuries` | `integer` | Publisher field `Fatal_Injuries` (`INTEGER`); no separate upstream field definition published. |
| `Total_Injuries` | `integer` | Publisher field `Total_Injuries` (`INTEGER`); no separate upstream field definition published. |
| `SPIA_Year` | `integer` | Publisher field `SPIA_Year` (`INTEGER`); no separate upstream field definition published. |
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
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/e1f91af9955b4ea28bc2fe8670ff8d35_0](https://opendata-cosagis.opendata.arcgis.com/datasets/e1f91af9955b4ea28bc2fe8670ff8d35_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Streets & Sidewalks](https://www.sa.gov/Directory/Departments/PWD/Streets-Sidewalks) — Street repair, pothole, cool pavement, and sidewalk programs
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
- [Transportation Department](https://www.sa.gov/Directory/Departments/Transportation) — Multimodal transportation, bike network, Major Thoroughfare Plan, and Vision Zero
