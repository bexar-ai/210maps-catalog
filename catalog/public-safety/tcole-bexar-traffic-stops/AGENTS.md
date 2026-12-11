# AGENTS.md — TCOLE Annual Traffic Stops & Racial Profiling Reports (Bexar County, 2011–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/tcole-bexar-traffic-stops.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/collection.json`
- **Upstream source:** `https://www.tcole.texas.gov/content/racial-profiling-reports`

## CRS & Storage Conventions

- **Geometry:** None (plain `ZSTD`-compressed tabular Parquet sorted by `agency_name, year` with `ROW_GROUP_SIZE=16384`).
- **Spatial joins:** Join municipal police agencies to `public-safety/bexar-municipal-crime-rates-2025` or `boundaries/other-cities-towns`, and Constable Pct 1–4 agencies to Bexar County Constable precinct polygons.

## Quirks & Caveats

- All personal contact fields (`chief_admin`, `report_officer`, `email`, `phone`, `signature`, `mailing_address`) were stripped prior to publication for strict zero-PII hygiene.
- HTML entities in 2018 department names were decoded, cross-year rows embedded in the 2024 TCOLE workbook were filtered out, and agencies were deduplicated on `(year, department_number)`.

## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- 15-year traffic stop trajectory for SAPD, BCSO, and Bexar Constables Pct 1-4
SELECT agency_name, year, total_stops, search_rate_pct, contraband_hit_rate_pct, result_arrest
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/tcole-bexar-traffic-stops.parquet')
WHERE department_number IN ('029218', '029100', '029101', '029102', '029103', '029104')
ORDER BY agency_name, year;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- 2025 stops by race/ethnicity share for top Bexar agencies
SELECT agency_name, total_stops,
       round(100.0 * race_hispanic_latino / total_stops, 1) AS hispanic_pct,
       round(100.0 * race_white / total_stops, 1) AS white_pct,
       round(100.0 * race_black / total_stops, 1) AS black_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/tcole-bexar-traffic-stops.parquet')
WHERE year = 2025 AND total_stops >= 1000
ORDER BY total_stops DESC;
```
