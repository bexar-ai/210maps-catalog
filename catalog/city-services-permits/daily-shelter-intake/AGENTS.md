# AGENTS.md — Animal Care Services Daily Shelter Intake

Published by City of San Antonio Animal Care Services (ACS) recording daily shelter animal intake and outcome counts.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/daily-shelter-intake`
- **Key attribute columns:** `Metric_Title`, `Metric_Description`, `Metric_Date`, `Actual_Value`, `Performance_Target`, `Total_Records`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Metric_Title", "Metric_Description", "Metric_Date", "Actual_Value", "Performance_Target", "Total_Records"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Metric_Title
SELECT "Metric_Title", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection daily-shelter-intake
uv run --python 3.13 tools/enrich_all.py --collections daily-shelter-intake
```
