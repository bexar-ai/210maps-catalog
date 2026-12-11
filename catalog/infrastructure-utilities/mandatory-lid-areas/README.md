# Mandatory Low Impact Development (LID) Areas

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/mandatory-lid-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

As per UDC Section 35-673, Low Impact Development (LID) is required for properties that are within River Improvement Overlay (RIO) Districts 1, 2, 4, 5, 6 or 7 and are directly adjacent to the San Antonio River or San Pedro Creek. LID design and construction shall be in accordance with UDC Section 35-210. These exhibits are intended to illustrate the limits of the mandatory LID areas. Subdivision of tracts within or adjacent to the mandatory LID areas may result in modification to the mandatory LID area boundary. Contact the Transportation & Capital Improvements (TCI) Storm Water Engineering Review Team for questions regarding the limits of mandatory LID areas and for guidance on LID design.

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/mandatory-lid-areas/mandatory-lid-areas.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/mandatory-lid-areas/mandatory-lid-areas.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/mandatory-lid-areas/mandatory-lid-areas.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `MLIDA` | `string` | Publisher field `MLIDA` (`VARCHAR`); no separate upstream field definition published. |
| `Acres` | `double` | Publisher field `Acres` (`DOUBLE`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `created_user` | `integer` | Publisher field `created_user` (`INTEGER`); no separate upstream field definition published. |
| `created_date` | `integer` | Publisher field `created_date` (`INTEGER`); no separate upstream field definition published. |
| `last_edited_user` | `integer` | Publisher field `last_edited_user` (`INTEGER`); no separate upstream field definition published. |
| `last_edited_date` | `integer` | Publisher field `last_edited_date` (`INTEGER`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/eb08cf65a57a4f3fb9ff97f46f2fa595_0](https://opendata-cosagis.opendata.arcgis.com/datasets/eb08cf65a57a4f3fb9ff97f46f2fa595_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
