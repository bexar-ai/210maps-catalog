# AGENTS.md — USDA Food Access Research Atlas (Bexar County Census Tracts)

USDA ERS 2025 Food Access Research Atlas (SNAP-Authorized Retailer Access Map) spatially joined to all 375 Bexar County 2020 Census Tracts.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/collection.json`
- **Upstream source:** `https://www.ers.usda.gov/data-products/food-access-research-atlas/download-the-data`
- **Primary join key:** `GEOID` (11-digit 2020 Census Tract FIPS, matches `economy-demographics/census-tracts-equity-variables`)

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326` (WGS 84 decimal degrees).
- **Distance prefixes:** `DD_SRAM_*` uses street-network driving distance (recommended for urban accessibility); `SD_SRAM_*` uses straight-line Euclidean distance (comparable to legacy 2019 FARA definitions).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- 1. Check food access status for any San Antonio coordinate
SELECT GEOID, tract_name, food_access_category, POP2020, PovertyRate,
       MedianFamilyIncome, TractSNAP, TractHUNV, dd_lapop1_10_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet')
WHERE ST_Contains(geometry, ST_Point(-98.532, 29.418));

-- 2. Top 10 Bexar tracts with highest low-income, low-access population (driving 1mi/10mi)
SELECT GEOID, tract_name, POP2020, DD_SRAM_LALOWI1_10 AS low_inc_low_access_pop,
       PovertyRate, TractHUNV AS no_vehicle_hh
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet')
WHERE DD_SRAM_LILATracts_1And10 = 1
ORDER BY DD_SRAM_LALOWI1_10 DESC
LIMIT 10;

-- 3. Join on GEOID with CoSA Census Tracts Equity Variables
SELECT f.GEOID, f.food_access_category, f.PovertyRate, e.OVERALL_EQUITY_SCORE
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-food-access/usda-food-access.parquet') f
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/census-tracts-equity-variables/census-tracts-equity-variables.parquet') e
  ON f.GEOID = e.GEOID
WHERE f.DD_SRAM_LILATracts_1And10 = 1
ORDER BY e.OVERALL_EQUITY_SCORE DESC
LIMIT 15;
```
