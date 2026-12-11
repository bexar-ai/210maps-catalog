# AGENTS.md — Building Permit Applications Submitted

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permit-applications/building-permit-applications.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permit-applications/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/building-permits`
- **Key attribute columns:** `PERMIT TYPE`, `PERMIT #`, `PROJECT NAME`, `WORK TYPE`, `ADDRESS`, `LOCATION`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.

## Quirks & Caveats

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream Accela `accelasubmitpermitsextract.csv` stores `EPSG:4326` (WGS84 lon/lat) coordinates inside `X_COORD`/`Y_COORD` (unlike older Hansen exports that used `EPSG:2278` feet); ingestion detects per-row CRS automatically.


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "PERMIT TYPE", "PERMIT #", "PROJECT NAME", "WORK TYPE", "ADDRESS", "LOCATION"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permit-applications/building-permit-applications.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permit-applications/building-permit-applications.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection building-permit-applications
uv run --python 3.13 tools/enrich_all.py --collections building-permit-applications
```
