# AGENTS.md — FBI Reported Hate Crime Incidents — Bexar County Agencies (1991–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/collection.json`
- **Upstream portal:** `https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `(ori, incident_date, incident_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression).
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

- Filtered from FBI CDE `additional-datasets/hate-crime/hate_crime.zip` (`hate_crime.csv`) to the 42 verified Bexar ORIs; 27 agencies reported at least one incident between 1992-02-27 and 2025-12-13.
- Upstream column typo `pug_agency_name` was replaced with canonical `agency_name` and normalized `municipality` from the verified Bexar ORI directory.
- Non-spatial tabular Parquet sorted by `(ori, incident_date, incident_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare Reported Hate Crimes Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (1992–2025)
SELECT municipality,
       agency_name,
       count(*) AS hate_crime_incidents,
       sum(victim_count) AS total_victims,
       min(data_year) AS first_year,
       max(data_year) AS last_year
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet')
WHERE agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY hate_crime_incidents DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top bias motivations across all Bexar County agencies since 2015
SELECT bias_desc, count(*) AS incidents, sum(victim_count) AS victims
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet')
WHERE data_year >= 2015
GROUP BY bias_desc
ORDER BY incidents DESC
LIMIT 15;
```
