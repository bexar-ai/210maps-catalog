# USDA Food Access Research Atlas (Bexar County Census Tracts)

**[Open in data browser](https://210maps.com/#/economy-demographics/usda-food-access/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for USDA SRAM indicator definitions, join keys, and tested DuckDB recipes.

## Overview

The USDA Economic Research Service (ERS) Food Access Research Atlas measures neighborhood-level access to healthy, affordable food across U.S. census tracts. This collection publishes the **2025 SNAP-Authorized Retailer Access Map (SRAM)** release (published July 2026 on 2020 Census Tracts), spatially joined 1-to-1 to all **375 Bexar County Census Tracts**:

- **178 low-income census tracts** (`LowIncomeTracts = 1`)
- **21 low-income & low-access tracts** at 1 mile urban / 10 miles rural driving distance (`DD_SRAM_LILATracts_1And10 = 1`)
- **103 low-income & low-access tracts** at 0.5 mile urban / 10 miles rural driving distance (`DD_SRAM_LILATracts_halfAnd10 = 1`)

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet')) = 0 -->

## Quick Start

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT food_access_category,
       count(*) AS tracts,
       sum(POP2020) AS population,
       round(avg(PovertyRate), 1) AS avg_poverty_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet')
GROUP BY food_access_category
ORDER BY population DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID` | `string` | 11-digit 2020 U.S. Census Tract FIPS GEOID (Bexar County prefix `48029`). |
| `tract_name` | `string` | Census Tract name from Bexar County Census Tracts boundary layer. |
| `geometry` | `string` | Feature geometry (Polygon/MultiPolygon) in WGS 84 (`EPSG:4326`). |
| `State` | `string` | State: State name |
| `County24` | `string` | County 2024: County name in 2024 |
| `Urban` | `integer` | Urban tract: Flag for urban tract |
| `POP2020` | `integer` | Population, tract total: Population count from 2020 census |
| `OHU2020` | `integer` | Housing units, total: Occupied housing unit count from 2020 census |
| `GroupQuartersFlag` | `double` | Group quarters, tract with high share: Flag for tract where >=67% |
| `PCTGQTRS` | `double` | Group quarters, tract population residing in, share: Percent of tract population residing in group quarters |
| `LowIncomeTracts` | `integer` | Low income tract: Flag for low income tract |
| `PovertyRate` | `double` | Tract poverty rate: Share of the tract population living with income at or below the Federal poverty thresholds for family size |
| `MedianFamilyIncome` | `double` | Tract median family income: Tract median family income |
| `TractLOWI` | `double` | Tract low-income population, number: Total count of low-income population in tract |
| `TractKids` | `integer` | Tract children age 0-17, number: Total count of children age 0-17 in tract |
| `TractSeniors` | `integer` | Tract seniors age 65+, number: Total count of seniors age 65+ in tract |
| `TractHUNV` | `double` | Tract housing units without a vehicle, number: Total count of housing units without a vehicle in tract |
| `TractSNAP` | `double` | Tract housing units receiving SNAP benefits, number: Total count of housing units receiving SNAP benefits in tract |
| `TractVeteran` | `double` | Tract Veteran population, number: Total count of Veteran population in tract |
| `DD_SRAM_LILATracts_1And10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low income and low access tract measured at 1 mile for urban areas and 10 miles for rural areas: Flag for low-income and low access when considering low accessibilty at 1 and 10 miles, calculated using driving (network-based) distance |
| `DD_SRAM_LILATracts_halfAnd10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low income and low access tract measured at 1/2 mile for urban areas and 10 miles for rural areas: Flag for low-income and low access when considering low accessibilty at 1/2 and 10 miles, calculated using driving (network-based) distance |
| `DD_SRAM_LILATracts_1And20` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low income and low access tract measured at 1 mile for urban areas and 20 miles for rural areas: Flag for low-income and low access when considering low accessibilty at 1 and 20 miles, calculated using driving (network-based) distance |
| `DD_SRAM_LILATracts_Vehicle` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low income and low access tract using vehicle access or low income and low access tract measured at 20 miles: Flag for low-income and low access when considering vehicle access or at 20 miles, calculated using driving (network-based) distance |
| `DD_SRAM_HUNVFlag` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Vehicle access, tract with low vehicle access: Flag for tract where >= 100 of households do not have a vehicle, and beyond 1/2 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_LA1and10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access tract at 1 mile for urban areas and 10 miles for rural areas: Flag for low access tract at 1 mile for urban areas or 10 miles for rural areas, calculated using driving (network-based) distance |
| `DD_SRAM_LAhalfand10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access tract at 1/2 mile for urban areas and 10 miles for rural areas: Flag for low access tract at 1/2 mile for urban areas or 10 miles for rural areas, calculated using driving (network-based) distance |
| `DD_SRAM_LA1and20` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access tract at 1 mile for urban areas and 20 miles for rural areas: Flag for low access tract at 1 mile for urban areas or 20 miles for rural areas, calculated using driving (network-based) distance |
| `DD_SRAM_LAPOP1_10` | `integer` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, population at 1 mile for urban areas and 10 miles for rural areas, number: Population count beyond 1 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_LAPOP05_10` | `integer` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, population at 1/2 mile for urban areas and 10 miles for rural areas, number: Population count beyond 1/2 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_LAPOP1_20` | `integer` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, population at 1 mile for urban areas and 20 miles for rural areas, number: Population count beyond 1 mile for urban areas or 20 miles for rural areas from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_LALOWI1_10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, low-income population at 1 mile for urban areas and 10 miles for rural areas, number: Low income population count beyond 1 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_LALOWI05_10` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, low-income population at 1/2 mile for urban areas and 10 miles for rural areas, number: Low income population count beyond 1/2 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_lahunv1` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Vehicle access, housing units without and low access at 1 mile, number: Housing units without vehicle count beyond 1 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_lahunvhalf` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Vehicle access, housing units without and low access at 1/2 mile, number: Housing units without vehicle count beyond 1/2 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_lasnap1` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, housing units receiving SNAP benefits at 1 mile, number: Housing units receiving SNAP benefits count beyond 1 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_lasnaphalf` | `double` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, housing units receiving SNAP benefits at 1/2 mile, number: Housing units receiving SNAP benefits count beyond 1/2 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_lakids1` | `integer` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, children age 0-17 at 1 mile, number: Kids population count beyond 1 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `DD_SRAM_laseniors1` | `integer` | Driving Distance, SNAP-authorized Retailer Access Map, Low access, seniors age 65+ at 1 mile, number: Seniors population count beyond 1 mile from SNAP-authorized foodstore, calculated using driving (network-based) distance |
| `SD_SRAM_LILATracts_1And10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low income and low access tract measured at 1 mile for urban areas and 10 miles for rural areas: Flag for low-income and low access when considering low accessibilty at 1 and 10 miles, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LILATracts_halfAnd10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low income and low access tract measured at 1/2 mile for urban areas and 10 miles for rural areas: Flag for low-income and low access when considering low accessibilty at 1/2 and 10 miles, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LILATracts_Vehicle` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low income and low access tract using vehicle access or low income and low access tract measured at 20 miles: Flag for low-income and low access when considering vehicle access or at 20 miles, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LA1and10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access tract at 1 mile for urban areas and 10 miles for rural areas: Flag for low access tract at 1 mile for urban areas or 10 miles for rural areas, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LAhalfand10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access tract at 1/2 mile for urban areas and 10 miles for rural areas: Flag for low access tract at 1/2 mile for urban areas or 10 miles for rural areas, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LAPOP1_10` | `integer` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access, population at 1 mile for urban areas and 10 miles for rural areas, number: Population count beyond 1 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LAPOP05_10` | `integer` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access, population at 1/2 mile for urban areas and 10 miles for rural areas, number: Population count beyond 1/2 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LALOWI1_10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access, low-income population at 1 mile for urban areas and 10 miles for rural areas, number: Low income population count beyond 1 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using straight-line (Euclidean-based) distance |
| `SD_SRAM_LALOWI05_10` | `double` | Straight-line Distance, SNAP-authorized Retailer Access Map, Low access, low-income population at 1/2 mile for urban areas and 10 miles for rural areas, number: Low income population count beyond 1/2 mile for urban areas or 10 miles for rural areas from SNAP-authorized foodstore, calculated using straight-line (Euclidean-based) distance |
| `food_access_category` | `string` | Derived tract classification combining USDA 2025 low-income status and driving-distance food access thresholds. |
| `dd_lapop1_10_pct` | `double` | Derived percentage of tract 2020 population living beyond 1 mile (urban) or 10 miles (rural) driving distance from a SNAP-authorized food retailer. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling row-group pruning. |

## Suggested Uses

- Mapping San Antonio food deserts (`DD_SRAM_LILATracts_1And10`, `DD_SRAM_LILATracts_halfAnd10`) alongside VIA Transit routes and City Council districts.
- Identifying high-need tracts combining low vehicle ownership (`TractHUNV`), SNAP participation (`TractSNAP`), and long driving distances to SNAP-authorized food retailers.
- Joining on `GEOID` with `economy-demographics/census-tracts-equity-variables` for multidimensional neighborhood equity analysis.

## Application Limitations & Inappropriate Uses

- USDA SRAM measures proximity to SNAP-authorized food retailers (supermarkets, supercenters, large/medium grocery stores) and does not capture food quality, pricing, cultural food preferences, or informal markets.
- Census tract boundaries reflect 2020 decennial tracts (`CensusTract20` -> `GEOID`); direct `GEOID` comparison with the older 2019 FARA/LRAM release (2010 tracts) requires a 2010-to-2020 tract crosswalk.

## Known Biases, Caveats & Data Preparation

- Built from official USDA ERS 2025 SRAM CSVs (`General Tract Characteristics`, `Driving Distance`, and `Straight Line Distance`), filtered to Bexar County (`48029`) and spatially joined on `GEOID` to Bexar County 2020 Census Tract polygons (`EPSG:4326`).
- Added two derived convenience fields: `food_access_category` (5-class categorical label for map rendering) and `dd_lapop1_10_pct` (share of tract population living beyond 1 mi urban / 10 mi rural driving distance).
- Hilbert-sorted GeoParquet 1.1 with `bbox` covering (`ZSTD`, `ROW_GROUP_SIZE=8192`).

## Official References & Provenance

- **Authoritative source:** [USDA ERS Food Access Research Atlas](https://www.ers.usda.gov/data-products/food-access-research-atlas/download-the-data)
- **Direct archive:** `https://www.ers.usda.gov/media/29395/2025-snap-authorized-retailer-access-map-sram-data.zip`
- **Producer:** USDA Economic Research Service (ERS)
- **License:** `CC0-1.0` (U.S. Federal Public Domain, 17 U.S.C. § 105)
