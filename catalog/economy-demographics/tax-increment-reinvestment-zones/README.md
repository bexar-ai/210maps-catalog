# Tax Increment Reinvestment Zones (TIRZ)

**[Open in data browser](https://210maps.com/#/economy-demographics/tax-increment-reinvestment-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a graphical polygon dataset of the Tax Improvement Reinvestment Zone (TIRZ) which is a geographic area of the zone covers approximately 5.53 square miles or 3,540 acres which includes 4,903 tax parcels representing approximately 2,734 parcel acres. Over the life of the TIRZ the boundary has been amended 8 times both adding and removing parcels.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `TIRZNumber` | `integer` | TIRZNum (ArcGIS field `TIRZNumber`). |
| `TIRZName` | `string` | Publisher field `TIRZName` (`VARCHAR`); no separate upstream field definition published. |
| `TIRZStatus` | `string` | Publisher field `TIRZStatus` (`VARCHAR`); no separate upstream field definition published. |
| `Acres` | `double` | Publisher field `Acres` (`DOUBLE`); no separate upstream field definition published. |
| `YearDesignated` | `integer` | Publisher field `YearDesignated` (`BIGINT`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/aaa1340d2e9948e7bc272d5a180e7c83_11](https://opendata-cosagis.opendata.arcgis.com/datasets/aaa1340d2e9948e7bc272d5a180e7c83_11)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
