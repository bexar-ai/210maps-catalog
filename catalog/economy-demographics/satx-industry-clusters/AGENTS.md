# AGENTS.md — San Antonio Industry Clusters

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/satx-industry-clusters/satx-industry-clusters.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/satx-industry-clusters/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/satx-industry-clusters`
- **Key attribute columns:** `Sector`, `Jobs`, `EmploymentPercentChange`, `AvgEarnings`, `GDP`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Sector", "Jobs", "EmploymentPercentChange", "AvgEarnings", "GDP"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/satx-industry-clusters/satx-industry-clusters.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Sector
SELECT "Sector", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/satx-industry-clusters/satx-industry-clusters.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection satx-industry-clusters
uv run --python 3.13 tools/enrich_all.py --collections satx-industry-clusters
```
