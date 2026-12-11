# AGENTS.md — COVID-19 Cases and Deaths by Age Group

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/maps/931bd887988641a7b467bb338adac895_0`
- **Key attribute columns:** `Date`, `Cases_0_19`, `Cases_20_29`, `Cases_30_39`, `Cases_40_49`, `Cases_50_59`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Date", "Cases_0_19", "Cases_20_29", "Cases_30_39", "Cases_40_49", "Cases_50_59"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Date
SELECT "Date", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-age-groups-tracker
uv run --python 3.13 tools/enrich_all.py --collections covid-19-age-groups-tracker
```
