# San Antonio Public Libraries

**[Open in data browser](https://210maps.com/#/city-services-permits/libraries/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a graphical point dataset depicting the location of the branch libraries of San Antonio, Texas.

Published by the San Antonio Public Library (SAPL) and CoSA GIS documenting public library branches, locations, and branch amenities across Bexar County. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/libraries/libraries.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/libraries/libraries.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/libraries/libraries.parquet') d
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
| `Address` | `string` | Publisher field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `Phone` | `string` | Publisher field `Phone` (`VARCHAR`); no separate upstream field definition published. |
| `Zipcode` | `string` | Publisher field `Zipcode` (`VARCHAR`); no separate upstream field definition published. |
| `Number` | `string` | Publisher field `Number` (`VARCHAR`); no separate upstream field definition published. |
| `PrefixDirection` | `string` | Publisher field `PrefixDirection` (`VARCHAR`); no separate upstream field definition published. |
| `StreetName` | `string` | Publisher field `StreetName` (`VARCHAR`); no separate upstream field definition published. |
| `StreetType` | `string` | Publisher field `StreetType` (`VARCHAR`); no separate upstream field definition published. |
| `Website` | `string` | Publisher field `Website` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Measuring neighborhood proximity and transit access to San Antonio Public Library branches and community amenities.

## Application Limitations & Inappropriate Uses

- Verify current operating hours, holiday closures, and branch services directly with San Antonio Public Library before visiting.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/51e73e2d96b6467a9eb43ddf4915d6f4_0](https://opendata-cosagis.opendata.arcgis.com/datasets/51e73e2d96b6467a9eb43ddf4915d6f4_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [San Antonio Public Library (SAPL)](https://www.mysapl.org/) — Backs Libraries and LibraryBranches GIS layers
