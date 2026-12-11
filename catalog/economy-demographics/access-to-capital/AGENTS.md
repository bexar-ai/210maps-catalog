# AGENTS.md — Access to Capital by Census Tract

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/access-to-capital/access-to-capital.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/access-to-capital/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/access-to-capital`
- **Key attribute columns:** `Program`, `Date`, `Census_Tract`, `Loan_Amount`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Program", "Date", "Census_Tract", "Loan_Amount"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/access-to-capital/access-to-capital.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Program
SELECT "Program", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/access-to-capital/access-to-capital.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection access-to-capital
uv run --python 3.13 tools/enrich_all.py --collections access-to-capital
```
