# AGENTS.md — Preliminary Plan Review Meetings

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/preliminary-plan-reviews`
- **Key attribute columns:** `Record ID`, `Application Type`, `Application Name`, `Project Name`, `Received Date`, `Type of Review`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.

## Quirks & Caveats

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream `accelalanddevplanrevextract.csv` stores `EPSG:4326` (WGS84 lon/lat) values inside `X-Coordinate`/`Y-Coordinate` alongside `Lat`/`Long`; ingestion detects per-row CRS automatically.


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Record ID", "Application Type", "Application Name", "Project Name", "Received Date", "Type of Review"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection preliminary-plan-reviews
uv run --python 3.13 tools/enrich_all.py --collections preliminary-plan-reviews
```
