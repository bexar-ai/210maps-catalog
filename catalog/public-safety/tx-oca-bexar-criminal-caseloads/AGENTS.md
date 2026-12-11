# AGENTS.md — Texas OCA Bexar County Criminal Court Caseloads (2018–2026)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/tx-oca-bexar-criminal-caseloads.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/Criminal-Caseload-CY-2023-2026/hp5g-u8vi`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `court, period_start_date` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Countywide Bexar County court aggregate; join to `boundaries/bexar-county-boundary` for county-level summaries.

## Quirks & Caveats

- Unified two official Texas OCA Socrata endpoints on `data.texas.gov`: `hp5g-u8vi` (monthly CY 2023–2026) and `bxc4-y9ux` (annual CY 2018–2022), filtered to `upper(county)='BEXAR'`.
- Derived `clearance_rate_pct` (`100 * cases_disposed / cases_added`) and `net_backlog_change` (`pending_end - pending_beginning`) for immediate docket-health analysis.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Annualized Bexar County District vs County criminal filings and clearance rates (2018-2026)
SELECT court, year,
       sum(cases_added) AS total_added,
       sum(cases_disposed) AS total_disposed,
       round(100.0 * sum(cases_disposed) / nullif(sum(cases_added), 0), 1) AS annual_clearance_pct,
       max(pending_end) AS peak_pending
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/tx-oca-bexar-criminal-caseloads.parquet')
GROUP BY court, year
ORDER BY court, year;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Monthly felony docket backlog trajectory in Bexar County District Courts
SELECT period_start_date, cases_added, cases_disposed, pending_end, net_backlog_change
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/tx-oca-bexar-criminal-caseloads.parquet')
WHERE court = 'District' AND period_granularity = 'monthly'
ORDER BY period_start_date;
```
