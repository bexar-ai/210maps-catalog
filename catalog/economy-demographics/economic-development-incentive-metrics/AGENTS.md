# AGENTS.md — Economic Development Incentive Metrics

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentive-metrics/economic-development-incentive-metrics.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentive-metrics/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/economic-development-incentive-metrics`
- **Key attribute columns:** `Category`, `Year`, `Amount`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Category", "Year", "Amount"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentive-metrics/economic-development-incentive-metrics.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Category
SELECT "Category", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentive-metrics/economic-development-incentive-metrics.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection economic-development-incentive-metrics
uv run --python 3.13 tools/enrich_all.py --collections economic-development-incentive-metrics
```
