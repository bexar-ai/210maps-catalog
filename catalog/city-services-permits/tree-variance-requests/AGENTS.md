# AGENTS.md — Tree Variance Requests

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/variance-requests`
- **Key attribute columns:** `Reporting Period`, `TPV #`, `Variance Type`, `Plat/AP#`, `Council District/ETJ`, `Location`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Reporting Period", "TPV #", "Variance Type", "Plat/AP#", "Council District/ETJ", "Location"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."Council District/ETJ" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection tree-variance-requests
uv run --python 3.13 tools/enrich_all.py --collections tree-variance-requests
```
