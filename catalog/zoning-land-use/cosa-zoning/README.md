# CoSA Zoning Districts

**[Open in data browser](https://210maps.com/#/zoning-land-use/cosa-zoning/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Overview of Zoning in San Antonio San Antonio requires that all properties be platted and zoned before construction or business operations. Zoning determines the permitted uses, building setbacks, and other development standards for each property. The city also has overlay districts that may impose additional design or use restrictions.

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `ZoneKey` | `integer` | Publisher field `ZoneKey` (`INTEGER`); no separate upstream field definition published. |
| `CaseNo` | `string` | Publisher field `CaseNo` (`VARCHAR`); no separate upstream field definition published. |
| `Base` | `string` | Base zoning district code under San Antonio UDC Chapter 35 (44 attested base districts; full table in AGENTS.md). |
| `SpecDistrict` | `string` | Special or overlay zoning district code under UDC Chapter 35 (39 attested codes; full table in AGENTS.md). |
| `SpecCondition` | `string` | Publisher field `SpecCondition` (`VARCHAR`); no separate upstream field definition published. |
| `SpecConditionDetail` | `string` | Publisher field `SpecConditionDetail` (`VARCHAR`); no separate upstream field definition published. |
| `Zoning` | `string` | Publisher field `Zoning` (`VARCHAR`); no separate upstream field definition published. |
| `OrdinanceKey` | `double` | Publisher field `OrdinanceKey` (`DOUBLE`); no separate upstream field definition published. |
| `ZoningDetail` | `string` | Publisher field `ZoningDetail` (`VARCHAR`); no separate upstream field definition published. |
| `BaseDescription` | `string` | Publisher field `BaseDescription` (`VARCHAR`); no separate upstream field definition published. |
| `SpecDistrictDescription` | `string` | Publisher field `SpecDistrictDescription` (`VARCHAR`); no separate upstream field definition published. |
| `EntryDate` | `integer` | Publisher field `EntryDate` (`BIGINT`); no separate upstream field definition published. |
| `ModifiedDate` | `integer` | Publisher field `ModifiedDate` (`BIGINT`); no separate upstream field definition published. |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/5cdc1086f57541e892154eb8e6e86782_12](https://opendata-cosagis.opendata.arcgis.com/datasets/5cdc1086f57541e892154eb8e6e86782_12)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [DSD Unified Development Code (UDC)](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/UDC) — Official DSD page for Chapter 35 Unified Development Code
- [DSD Zoning](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/Zoning) — Official zoning overview cited directly in CoSA Zoning FeatureServer metadata
- [DSD Codes & Ordinances](https://www.sa.gov/Directory/Departments/DSD/Codes-Ordinances) — Index of municipal building, fire, sign, and UDC Chapter 35 ordinances (links to Municode)
- [DSD Zoning Commission](https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Zoning-Commission) — Zoning Commission board and case information
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
