# AGENTS.md — Texas DPS Crime in Texas by Agency (Bexar County, 2019–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/tx-dps-bexar-crime-by-agency.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/collection.json`
- **Upstream source:** `https://www.dps.texas.gov/section/crime-records/crime-texas`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `agency_name, year` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Join `ori` to `public-safety/bexar-municipal-crime-rates-2025` for 2025 municipal polygon mapping.

## Quirks & Caveats

- Compiled from all 7 official Texas DPS annual Crime by Jurisdiction workbooks (2019–2025), extracting every agency on the `BEXAR` tab plus `SCHERTZ PD` and `CIBOLO PD` (`GUADALUPE` tab) and `LYTLE PD` (`ATASCOSA` tab).
- Joined agency-level `family_violence_incidents`, `sexual_assault_incidents`, and `hate_crime_incidents` from each annual workbook's specialty tabs with 100% name normalization across all 7 years.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- 7-year crime trend for San Antonio PD and Bexar County Sheriff's Office
SELECT agency_name, year, population, offenses, rate_per_100k, clearance_pct, arrests
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/tx-dps-bexar-crime-by-agency.parquet')
WHERE ori IN ('TXSPD0000', 'TX0150000')
ORDER BY agency_name, year;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- 2025 family violence and violent offense totals across Bexar suburban municipalities
SELECT agency_name, population, violent_offenses, property_offenses, family_violence_incidents
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/tx-dps-bexar-crime-by-agency.parquet')
WHERE year = 2025 AND population > 0
ORDER BY violent_offenses DESC;
```
