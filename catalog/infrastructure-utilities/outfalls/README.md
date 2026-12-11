# Stormwater Outfalls

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/outfalls/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Outfalls.

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `CartID` | `integer` | Publisher field `CartID` (`INTEGER`); no separate upstream field definition published. |
| `OutfallType` | `string` | Type (ArcGIS field `OutfallType`). Coded values (7): `Chute`=Chute, `Flume`=Flume, `Multi Box Culvert`=Multi Box Culvert, `Pipe`=Pipe, `Single Box Culvert`=Single Box Culvert, `Other`=Other (+1 more in AGENTS.md). |
| `Material` | `string` | Coded values (13): `Brick`=Brick, `Cast Iron`=Cast Iron, `Clay`=Clay, `Corrugated Metal Pipe`=Corrugated Metal Pipe, `Concrete`=Concrete, `Corrugated Polyethylene Pipe`=Corrugated Polyethylene Pipe (+7 more in AGENTS.md). |
| `Width` | `integer` | Publisher field `Width` (`INTEGER`); no separate upstream field definition published. |
| `Height` | `integer` | Publisher field `Height` (`INTEGER`); no separate upstream field definition published. |
| `Diameter` | `integer` | Publisher field `Diameter` (`INTEGER`); no separate upstream field definition published. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/08237b447aec4271b725d52bbb9d2233_0](https://opendata-cosagis.opendata.arcgis.com/datasets/08237b447aec4271b725d52bbb9d2233_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
