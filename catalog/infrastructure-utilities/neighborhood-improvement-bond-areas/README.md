# Neighborhood Improvement Bond Areas

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/neighborhood-improvement-bond-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

On May 6, 2017, voters approved Proposition 6 for the City’s 2017-2022 Bond Program, authorizing the city to issue bonds in the amount of $20 million to acquire real property within the City Council approved 12 Neighborhood Improvement Areas. The Neighborhood Improvements Bond funds will be used to facilitate private sector and/or non-profit development of single-family, multi-family or mixed-use affordable/workforce housing consistent with the 2017 Urban Renewal Plan. This program is designed to serve low-to-moderate income working families with a required minimum of half of the housing units serving families earning 80% of the Area Median Income or less, allowing these families to eliminate the cost-burden of today’s housing and rental prices.

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/neighborhood-improvement-bond-areas/neighborhood-improvement-bond-areas.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/neighborhood-improvement-bond-areas/neighborhood-improvement-bond-areas.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/neighborhood-improvement-bond-areas/neighborhood-improvement-bond-areas.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `BondArea` | `double` | Publisher field `BondArea` (`DOUBLE`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/07291ffb50bf425bbc36f781708db70e_0](https://opendata-cosagis.opendata.arcgis.com/datasets/07291ffb50bf425bbc36f781708db70e_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
