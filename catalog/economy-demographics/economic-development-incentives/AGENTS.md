# AGENTS.md — Economic Development Incentives and Chapter 380 Programs

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/economic-development-department-incentives-and-programs`
- **Key attribute columns:** `Company Name`, `Project Location`, `Agreement Type`, `Agreement URL`, `Ordinance Date`, `Ordinance Number(s)`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Company Name", "Project Location", "Agreement Type", "Agreement URL", "Ordinance Date", "Ordinance Number(s)"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Project Location
SELECT "Project Location", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection economic-development-incentives
uv run --python 3.13 tools/enrich_all.py --collections economic-development-incentives
```
