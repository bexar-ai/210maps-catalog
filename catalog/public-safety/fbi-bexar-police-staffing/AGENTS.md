# AGENTS.md — FBI Law Enforcement Employees & Police Staffing — Bexar County Agencies (1960–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/collection.json`
- **Upstream portal:** `https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `(ori, data_year)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression).
- **Row-group pruning:** Filter on `ori` first (e.g., `WHERE ori = 'TX0150100'` for Alamo Heights PD or `WHERE ori = 'TX0153000'` for Helotes PD) so DuckDB `httpfs` reads only the relevant row group(s).
- **Spatial joins:** Join `municipality` to `boundaries/other-cities-towns` (`Name`), `boundaries/cosa-boundary` (`San Antonio`), and `boundaries/bexar-county-boundary` (`Unincorporated Bexar County`) for countywide mapping.
- **Cross-table joins:** Join on `ori` (and `year`/`data_year` or `incident_id`) across `fbi-nibrs-bexar-incidents`, `fbi-nibrs-bexar-arrests`, `fbi-bexar-police-staffing`, `fbi-bexar-hate-crimes`, and `fbi-bexar-leoka`.

## Key Bexar County ORIs

| ORI | Agency | Municipality |
| --- | --- | --- |
| `TXSPD0000` | San Antonio Police Department | San Antonio |
| `TX0150000` | Bexar County Sheriff's Office | Unincorporated Bexar County |
| `TX0150100` | Alamo Heights Police Department | Alamo Heights |
| `TX0153000` | Helotes Police Department | Helotes |
| `TX0151600` | Live Oak Police Department | Live Oak |
| `TX0940200` | Schertz Police Department | Schertz |
| `TX0151400` | Universal City Police Department | Universal City |

## Quirks & Caveats

- Filtered from FBI CDE `additional-datasets/law-enforcement/lee_1960_2025.csv` to the 42 verified Bexar ORIs (41 agencies present from 1960–2025; Saint Hedwig PD joined NIBRS in 2026 and has no LEE rows through 2025).
- Upstream column typos `male_cilvilian_ct` and `female_cilvilian_ct` were normalized to `male_civilian_ct` and `female_civilian_ct`, and `officers_per_1k` was computed explicitly alongside upstream `total_employees_per_1k` (`pe_ct_per_1000`).
- Non-spatial tabular Parquet sorted by `(ori, data_year)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare 2025 Sworn Officers, Civilians & Officers per 1,000 Residents Across Bexar Agencies
SELECT municipality,
       agency_name,
       population,
       officer_ct,
       civilian_ct,
       total_employees_ct,
       officers_per_1k,
       total_employees_per_1k
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet')
WHERE data_year = 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
ORDER BY officers_per_1k DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- 25-year sworn officer growth across fast-growing Bexar suburbs (2000 vs 2025)
SELECT municipality,
       max(CASE WHEN data_year = 2000 THEN officer_ct END) AS officers_2000,
       max(CASE WHEN data_year = 2025 THEN officer_ct END) AS officers_2025,
       max(CASE WHEN data_year = 2025 THEN population END) AS pop_2025
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet')
WHERE data_year IN (2000, 2025)
  AND agency_type = 'City'
GROUP BY municipality
HAVING officers_2025 IS NOT NULL
ORDER BY officers_2025 DESC
LIMIT 15;
```
