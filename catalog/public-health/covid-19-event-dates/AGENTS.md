# AGENTS.md — COVID-19 Event Timeline

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-event-dates/covid-19-event-dates.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-event-dates/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/maps/daf7f0d00a424b2396b0fcb26ea3b5f5_0`
- **Key attribute columns:** `Onset_Date`, `Number_of_Cases`, `F5DayAvg`, `ObjectId`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Onset_Date", "Number_of_Cases", "F5DayAvg", "ObjectId"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-event-dates/covid-19-event-dates.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Onset_Date
SELECT "Onset_Date", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-event-dates/covid-19-event-dates.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-event-dates
uv run --python 3.13 tools/enrich_all.py --collections covid-19-event-dates
```
