# AGENTS.md — Texas OAG Custodial Deaths Report (Bexar County, 2005–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/tx-oag-bexar-custodial-deaths.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/Custodial-Deaths-Report/ypvi-69jj`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `death_date, agency_name, record_id` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Join `location_zip` to `boundaries/bexar-zip-codes` for ZIP-level aggregation.

## Quirks & Caveats

- Deduplicated 1,204 raw Socrata revision rows in `ypvi-69jj` (`upper(county)='BEXAR'`) to unique `record_id` values keeping `current_version = 1` / highest `version_number`, and unioned with Bexar-agency/location records in TJI's cleaned OAG Custodial Death Report extract.
- For privacy and PII hygiene, deceased individual first, middle, and last names, dates of birth, and exact street addresses were strictly excluded.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Annual custodial deaths in Bexar County by manner of death
SELECT death_year, manner_of_death, count(*) AS deaths
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/tx-oag-bexar-custodial-deaths.parquet')
WHERE death_year IS NOT NULL
GROUP BY death_year, manner_of_death
ORDER BY death_year DESC, deaths DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Breakdown by custody facility type
SELECT type_of_custody, count(*) AS deaths, round(avg(age), 1) AS avg_age
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/tx-oag-bexar-custodial-deaths.parquet')
GROUP BY type_of_custody
ORDER BY deaths DESC;
```
