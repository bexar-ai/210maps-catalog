# AGENTS.md — Building Permits Issued

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/building-permits`
- **Key attribute columns:** `PERMIT TYPE`, `PERMIT #`, `PROJECT NAME`, `WORK TYPE`, `ADDRESS`, `LOCATION`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream Accela `permits_issued.csv` mixes `EPSG:2278` (feet) and `EPSG:4326` (lon/lat) inside the same `X_COORD`/`Y_COORD` columns; ingestion detects each row's coordinate system and normalizes all valid records into a single consistent CRS.


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "PERMIT TYPE", "PERMIT #", "PROJECT NAME", "WORK TYPE", "ADDRESS", "LOCATION"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection building-permits
uv run --python 3.13 tools/enrich_all.py --collections building-permits
```
