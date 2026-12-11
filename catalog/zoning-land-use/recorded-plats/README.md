# Recorded Plats

**[Open in data browser](https://210maps.com/#/zoning-land-use/recorded-plats/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This dataset was created January 2018 and maintained to capture the approximate location of recorded plat boundaries within City of San Antonio Municipal boundaries and City of San Antonio Extra-Territorial Jurisdiction area. Data includes recorded plat boundaries recorded in 2016 to current. Maintained for land development, land permitting, land addressing, land zoning and land management GIS data.

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/recorded-plats/recorded-plats.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/recorded-plats/recorded-plats.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/recorded-plats/recorded-plats.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:6588', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `PlatNumber` | `string` | Publisher field `PlatNumber` (`VARCHAR`); no separate upstream field definition published. |
| `PlatName` | `string` | Publisher field `PlatName` (`VARCHAR`); no separate upstream field definition published. |
| `RecordationDate` | `integer` | Publisher field `RecordationDate` (`BIGINT`); no separate upstream field definition published. |
| `Engineer` | `string` | Publisher field `Engineer` (`VARCHAR`); no separate upstream field definition published. |
| `created_date` | `integer` | Publisher field `created_date` (`BIGINT`); no separate upstream field definition published. |
| `last_edited_date` | `integer` | Publisher field `last_edited_date` (`BIGINT`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:6588`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Screening base zoning classifications, special overlay districts (RIO, AHOD, MAOZ, MLOD, MPOD, Historic), and SA Tomorrow future land use designations.
- Analyzing development patterns, subdivision platting, and historic landmark distribution across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding zoning verification letter; official zoning status must be confirmed with the Development Services Department and governing City Council ordinances.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:6588` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/de8507d8f4ab45949b69e70b13d6c006_1](https://opendata-cosagis.opendata.arcgis.com/datasets/de8507d8f4ab45949b69e70b13d6c006_1)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [DSD Unified Development Code (UDC)](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/UDC) — Official DSD page for Chapter 35 Unified Development Code
- [DSD Zoning](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/Zoning) — Official zoning overview cited directly in CoSA Zoning FeatureServer metadata
- [DSD Codes & Ordinances](https://www.sa.gov/Directory/Departments/DSD/Codes-Ordinances) — Index of municipal building, fire, sign, and UDC Chapter 35 ordinances (links to Municode)
- [DSD Zoning Commission](https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Zoning-Commission) — Zoning Commission board and case information
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
