# AGENTS.md — COVID-19 Daily Surveillance Data

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/datasets/169c6f6f455f48cea585f3624d11d393_0`
- **Key attribute columns:** `objectid`, `globalid`, `reporting_date`, `total_case_daily_change`, `total_case_cumulative`, `deaths_daily_change`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; non-spatial/dummy-geometry rows are stored cleanly as tabular Parquet with Bexar County area-of-interest bbox.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "objectid", "globalid", "reporting_date", "total_case_daily_change", "total_case_cumulative", "deaths_daily_change"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by deaths_daily_change
SELECT "deaths_daily_change", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-daily-surveillance
uv run --python 3.13 tools/enrich_all.py --collections covid-19-daily-surveillance
```
