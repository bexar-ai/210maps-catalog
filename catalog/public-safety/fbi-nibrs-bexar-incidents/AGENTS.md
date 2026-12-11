# AGENTS.md — FBI NIBRS Reported Crime Incidents & Offenses — All 42 Bexar County Agencies (2018–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/collection.json`
- **Upstream portal:** `https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `(ori, incident_date, incident_id, offense_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression so single-municipality queries (e.g., Alamo Heights PD or Helotes PD) prune to a single row group).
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

- Constructed from all 8 annual FBI CDE Texas NIBRS bulk ZIP archives (`nibrs/incident/{2018..2025}/TX-{YEAR}.zip`), harmonizing pre-2021 (`OFFENSE_TYPE_ID`, `DD-MON-YY` dates) and 2021–2025 (`offense_code`, ISO `YYYY-MM-DD` dates) schemas.
- Filtered strictly to the 42 verified Bexar County and Bexar-straddling ORIs; 39 agencies reported incidents during 2018–2025 (Saint Hedwig PD joined NIBRS in January 2026, while Southwest ISD PD and Universal City Fire Marshal recorded zero published incidents through 2025).
- Non-spatial tabular Parquet sorted by `(ori, incident_date, incident_id, offense_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression; `extent.spatial.bbox` reflects the Bexar County area of interest.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Compare Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (2021–2025)
SELECT municipality,
       agency_name,
       count(DISTINCT incident_id) AS incidents,
       count(*) AS offense_rows,
       sum(CASE WHEN crime_against = 'Person' THEN 1 ELSE 0 END) AS person_offenses,
       sum(CASE WHEN crime_against = 'Property' THEN 1 ELSE 0 END) AS property_offenses
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet')
WHERE year BETWEEN 2021 AND 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY incidents DESC;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Fast row-group-pruned query for a single suburban PD (Alamo Heights PD, 1 row group)
SELECT year, offense_category, count(*) AS offenses
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet')
WHERE ori = 'TX0150100'
  AND year >= 2023
GROUP BY year, offense_category
ORDER BY year DESC, offenses DESC
LIMIT 20;
```
