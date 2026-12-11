# Flood-Related Fatalities in Bexar County (1993–Present)

**[Open in data browser](https://210maps.com/#/environment-agriculture/flood-fatalities-bexar/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Historical geocoded record of 53 flood-related fatalities across San Antonio and Bexar County from 1993 through 2025/2026 published by City of San Antonio GIS / Public Works Storm Water, detailing incident date, creek/roadway location, circumstance (`Vehicle/Towed Trailer`, `In Water`, `Outside/Open Areas`), jurisdiction, ZIP code, and event narrative.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bexar County flood fatalities by circumstance and decade
SELECT (Year / 10) * 10 AS decade, Location_Type, count(*) AS fatalities
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet')
GROUP BY 1, 2
ORDER BY decade, fatalities DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OID` | `integer` | ArcGIS sequential object identifier. |
| `Location` | `string` | Roadway intersection, creek, or address where the flood fatality occurred. |
| `Location_Type` | `string` | Circumstance category (`Vehicle/Towed Trailer`, `In Water`, `Outside/Open Areas`). |
| `Fatalities` | `integer` | Fatality count per record (`1` per row). |
| `Name` | `string` | Deceased individual name from public NWS/municipal historical record (`N/A` where unrecorded). |
| `Age` | `integer` | Recorded age in years. |
| `Gender` | `string` | Recorded gender (`Male`, `Female`). |
| `Description` | `string` | Historical incident summary compiled from NWS Storm Data and municipal records. |
| `Counicl_District` | `string` | San Antonio City Council District (`01`–`10`) or `Outside COSA` (upstream spelling preserved). |
| `Zipcode` | `string` | 5-digit ZIP code of the incident location. |
| `Jurisdiction` | `string` | Municipality or unincorporated Bexar County (note upstream spelling `Unincorpoarted` on 3 rows). |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `EventDate` | `string` | ISO-8601 incident date (`YYYY-MM-DD`) converted from upstream epoch milliseconds. |
| `Year` | `integer` | Four-digit incident calendar year (`1993`–`2026`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Identifying recurring flash-flood danger corridors (such as Perrin Beitel, Salado Creek, Elm Creek, and low-water crossings) to prioritize HALT flood gates, signage, and bridge reconstruction.
- Public flood-safety education highlighting that the majority of Bexar County flood fatalities (31 of 53) involve vehicles attempting to cross flooded roadways.
- Correlating multi-fatality historic storms (October 1998, July 2002, June 2025) with FEMA floodways and drainage master plans.

## Application Limitations & Inappropriate Uses

- Contains historical records compiled from NWS Storm Data, local reporting, and municipal archives; coordinates reflect approximate incident or recovery locations rather than survey-grade GPS points, and multiple victims from a single storm event may share identical coordinates.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84). Upstream epoch-millisecond `Date` was converted to ISO `EventDate` (`YYYY-MM-DD`) plus integer `Year` for clean SQL filtering.
- Upstream column typo `Counicl_District` and value typo `Unincorpoarted` (in `Jurisdiction`, 3 rows) are preserved verbatim from the City of San Antonio source layer so schemas remain 1:1 traceable.
- Contains historical public-record deceased individual names and NWS event descriptions as published by the City of San Antonio; handle respectfully in public visualizations.

## Official References & Provenance

- **Authoritative upstream source:** [CoSA ArcGIS Online Flood_Related_Fatalities_Bexar_County FeatureServer Layer 0](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Flood_Related_Fatalities_Bexar_County/FeatureServer/0)
- **Producer:** [City of San Antonio Public Works / GIS](https://www.sa.gov/Directory/Departments/PWD/Storm-Water)
- **License:** `other` ([City of San Antonio Privacy Policy, GIS Disclaimer, and Terms](https://www.sa.gov/Disclaimer))
- [CoSA Public Works Storm Water Engineering](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — City of San Antonio flood mitigation and drainage programs
- [BexarFlood.org — Turn Around Don't Drown](https://www.bexarflood.org/) — Live low-water crossing closures and flood safety guidance
