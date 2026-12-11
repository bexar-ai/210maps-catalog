# AGENTS.md — Businesses by ZIP Code

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/business-by-zip-code/business-by-zip-code.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/business-by-zip-code/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/business-by-zip-code`
- **Key attribute columns:** `ZipCode`, `Establishments`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "ZipCode", "Establishments"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/business-by-zip-code/business-by-zip-code.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top 15 ZIP codes by record volume
SELECT CAST("ZipCode" AS VARCHAR) AS zip_code, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/business-by-zip-code/business-by-zip-code.parquet')
WHERE "ZipCode" IS NOT NULL
GROUP BY 1
ORDER BY record_count DESC
LIMIT 15;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection business-by-zip-code
uv run --python 3.13 tools/enrich_all.py --collections business-by-zip-code
```
