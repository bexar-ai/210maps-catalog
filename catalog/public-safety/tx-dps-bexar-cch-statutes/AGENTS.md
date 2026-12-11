# AGENTS.md — Texas DPS CCH Bexar County Arrests & Convictions by Penal Code Statute (2023–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/tx-dps-bexar-cch-statutes.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/collection.json`
- **Upstream source:** `https://www.dps.texas.gov/section/crime-records/criminal-history-statistics`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `record_type, statute, citation, offense_description` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Countywide Bexar County aggregate; join to `boundaries/bexar-county-boundary` for county-level summaries.

## Quirks & Caveats

- Extracted all `County = 'BEXAR'` rows from Texas DPS 2026 CCH summary workbooks (`aareststatscnty26.xlsx` and `convstatscnty26.xlsx`, covering calendar years 2023–2025 as of 2026-01-13).
- Parsed the trailing 8-digit DPS offense code into `offense_code` and added annual and 3-year adult+juvenile totals (`total_2023`, `total_2024`, `total_2025`, `total_3yr`).

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Top Bexar County conviction statutes (2023-2025 combined)
SELECT statute, citation, offense_description, adult_2025, juvenile_2025, total_3yr
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/tx-dps-bexar-cch-statutes.parquet')
WHERE record_type = 'conviction'
ORDER BY total_3yr DESC
LIMIT 20;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare Adult vs Juvenile arrest totals by statutory code family (PC, HSC, TC, etc.)
SELECT statute,
       sum(adult_2025) AS adult_2025,
       sum(juvenile_2025) AS juvenile_2025,
       sum(total_3yr) AS total_3yr
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/tx-dps-bexar-cch-statutes.parquet')
WHERE record_type = 'arrest'
GROUP BY statute
ORDER BY total_3yr DESC;
```
