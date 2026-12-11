# AGENTS.md — Texas Comptroller Mixed Beverage Gross Receipts (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `location_zip`, `obligation_end_date_yyyymmdd` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Join `location_zip` to `boundaries/bexar-zip-codes` (`ZIP`) or `economy-demographics/hud-fair-market-rents` (`ZIP`) for ZIP-level mapping.

## Quirks & Caveats

- Filtered to Bexar County via Texas Comptroller code `location_county='015'` (not Census FIPS `029`).
- Non-spatial tabular Parquet sorted by `(location_zip, obligation_end_date_yyyymmdd, location_name)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression for fast ZIP- and date-pruned HTTP range queries.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Fast row-group-pruned query for a single Bexar ZIP code
SELECT location_name, location_city, obligation_end_date_yyyymmdd,
       liquor_receipts, wine_receipts, beer_receipts, total_receipts
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet')
WHERE location_zip = '78205'
  AND obligation_end_date_yyyymmdd >= '2026-01-01'
ORDER BY total_receipts DESC
LIMIT 20;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Annual Bexar County hospitality receipts trend
SELECT substr(obligation_end_date_yyyymmdd, 1, 4) AS year,
       count(*) AS filings,
       sum(total_receipts) AS total_receipts_usd
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet')
GROUP BY 1
ORDER BY 1 DESC;
```
