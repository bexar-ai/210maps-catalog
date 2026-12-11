# AGENTS.md — FBI NIBRS Arrestee Records — All 42 Bexar County Agencies (2018–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/collection.json`
- **Upstream portal:** `https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `(ori, arrest_date, arrestee_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression for fast agency-pruned HTTP range queries).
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

- Harmonized across 2018–2025 Texas NIBRS extracts (`OFFENSE_TYPE_ID` pre-2021 vs. `offense_code` 2021–2025; `DD-MON-YY` vs. ISO `YYYY-MM-DD`).
- 37 of the 42 verified Bexar ORIs recorded incident-linked arrests during 2018–2025. A small number of late arrests for December 2025 incidents carry January–February 2026 `arrest_date` values.
- Non-spatial tabular Parquet sorted by `(ori, arrest_date, arrestee_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare Arrest Volume & Arrest Types Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (2021–2025)
SELECT municipality,
       agency_name,
       count(*) AS total_arrests,
       sum(CASE WHEN arrest_type = 'On View' THEN 1 ELSE 0 END) AS on_view,
       sum(CASE WHEN arrest_type = 'Taken INTO Custody' THEN 1 ELSE 0 END) AS custody,
       sum(CASE WHEN arrest_type = 'Summoned / Cited' THEN 1 ELSE 0 END) AS cited,
       round(avg(age_num), 1) AS mean_age
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet')
WHERE year BETWEEN 2021 AND 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY total_arrests DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top arrest offense categories for Helotes PD (TX0153000) and Alamo Heights PD (TX0150100)
SELECT municipality, offense_category, count(*) AS arrests
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet')
WHERE ori IN ('TX0150100', 'TX0153000')
  AND year >= 2021
GROUP BY municipality, offense_category
ORDER BY municipality, arrests DESC;
```
