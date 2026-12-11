# AGENTS.md — FBI LEOKA Law Enforcement Officers Assaulted — Bexar County Agencies (1995–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/collection.json`
- **Upstream portal:** `https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `(ori, data_year, activity_code)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression).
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

- Upstream `LEOKA_1995_2025.zip` swaps the filenames of its two CSVs: `LEOKA_ASSAULT_TIME_WEAPON_INJURY_1995_2025.csv` actually holds the clean annual agency-by-activity assignment/weapon/clearance table used here, whereas `LEOKA_ASSIGNMENT_ACTIVITY_1995_2025.csv` exhibits a multi-month join fan-out bug in upstream FBI exports and contains no non-empty killed counts for Bexar County.
- 33 of the 42 verified Bexar ORIs reported at least one officer assault during 1995–2025.
- Non-spatial tabular Parquet sorted by `(ori, data_year, activity_code)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare Officer Assaults by Weapon & Activity Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (1995–2025)
SELECT municipality,
       agency_name,
       sum(total_assaults_by_assignment) AS total_assaults,
       sum(weapon_firearm) AS firearm_assaults,
       sum(weapon_knife) AS knife_assaults,
       sum(weapon_hands_fists_feet) AS hands_fists_feet,
       sum(cleared_count) AS cleared_assaults
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet')
WHERE agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY total_assaults DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Most hazardous officer activities across Bexar County (2020-2025)
SELECT activity_code,
       activity_name,
       sum(total_assaults_by_assignment) AS assaults,
       sum(weapon_firearm) AS firearm_assaults,
       sum(cleared_count) AS cleared
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet')
WHERE data_year >= 2020
GROUP BY activity_code, activity_name
ORDER BY assaults DESC;
```
