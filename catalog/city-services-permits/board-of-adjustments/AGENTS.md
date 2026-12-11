# AGENTS.md — Board of Adjustment Cases

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/board-of-adjustments`
- **Key attribute columns:** `Case Number`, `Applicant`, `Owner`, `Site Address`, `Application Request`, `Request Type`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Case Number", "Applicant", "Owner", "Site Address", "Application Request", "Request Type"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."City Council District" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection board-of-adjustments
uv run --python 3.13 tools/enrich_all.py --collections board-of-adjustments
```
