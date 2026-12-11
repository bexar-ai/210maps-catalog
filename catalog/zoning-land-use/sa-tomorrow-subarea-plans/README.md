# SA Tomorrow Sub-Area Plans

**[Open in data browser](https://210maps.com/#/zoning-land-use/sa-tomorrow-subarea-plans/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

As stated in Chapter 17 of the SA Tomorrow Comprehensive Plan, the Comprehensive Planning Program is the city’s coordinated approach and process for public planning that will guide the city’s long range development efforts. Sub-area plans provide detailed strategies regarding land use, transportation, infrastructure and facilities for specific geographies. Regional centers are major activity and employment centers in San Antonio that are expected to capture new housing and job growth in the next 30 years. These plan will take up to 18 months to develop and will updated every 10-15 years. Community plans protect and enhance the city’s neighborhoods. The purpose is to develop actionable strategies at a manageable and implementable scale. Community plans will represent multiple neighborhoods (5-8 generally) and be updated every 10-12 years.

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/sa-tomorrow-subarea-plans/sa-tomorrow-subarea-plans.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/sa-tomorrow-subarea-plans/sa-tomorrow-subarea-plans.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/sa-tomorrow-subarea-plans/sa-tomorrow-subarea-plans.parquet') d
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
| `SquareMiles` | `double` | Publisher field `SquareMiles` (`DOUBLE`); no separate upstream field definition published. |
| `Phase` | `integer` | Publisher field `Phase` (`INTEGER`); no separate upstream field definition published. |
| `PlanType` | `string` | Publisher field `PlanType` (`VARCHAR`); no separate upstream field definition published. |
| `SubPlanID` | `string` | Publisher field `SubPlanID` (`VARCHAR`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `Acres` | `double` | Publisher field `Acres` (`DOUBLE`); no separate upstream field definition published. |
| `PlanStatus` | `string` | Plan Status (ArcGIS field `PlanStatus`). |
| `URL` | `string` | Publisher field `URL` (`VARCHAR`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Screening base zoning classifications, special overlay districts (RIO, AHOD, MAOZ, MLOD, MPOD, Historic), and SA Tomorrow future land use designations.
- Analyzing development patterns, subdivision platting, and historic landmark distribution across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding zoning verification letter; official zoning status must be confirmed with the Development Services Department and governing City Council ordinances.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/4e67cbcf249a464cb8cef0738ddbb1b1_0](https://opendata-cosagis.opendata.arcgis.com/datasets/4e67cbcf249a464cb8cef0738ddbb1b1_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [DSD Unified Development Code (UDC)](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/UDC) — Official DSD page for Chapter 35 Unified Development Code
- [DSD Zoning](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/Zoning) — Official zoning overview cited directly in CoSA Zoning FeatureServer metadata
- [DSD Codes & Ordinances](https://www.sa.gov/Directory/Departments/DSD/Codes-Ordinances) — Index of municipal building, fire, sign, and UDC Chapter 35 ordinances (links to Municode)
- [DSD Zoning Commission](https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Zoning-Commission) — Zoning Commission board and case information
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
