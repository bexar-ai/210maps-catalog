# AGENTS.md — Bexar County Building Footprints (FEMA USA Structures)

Countywide Bexar County building footprints (705,709 structures) from FEMA / ORNL USA Structures (June 2025) in Hilbert-sorted GeoParquet 1.1 (`ROW_GROUP_SIZE=8192`).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/collection.json`
- **Upstream source:** `https://gis-fema.hub.arcgis.com/pages/usa-structures`
- **Key columns:** `BUILD_ID`, `OCC_CLS`, `PRIM_OCC`, `PROP_ADDR`, `PROP_ZIP`, `HEIGHT` (meters), `SQFEET`, `CENSUSCODE`, `POP_MEDIAN`

## Performance & Unit Conventions

- **Row-group pruning:** Hilbert-sorted with `ROW_GROUP_SIZE=8192` (~87 row groups). Always include `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` / `ST_Contains` so DuckDB-WASM reads <2 MB!
- **Units:** `HEIGHT` is in **meters** (multiply by `3.28084` for feet); `SQFEET` is square feet; `SQMETERS` is square meters.
- **Tract join:** `CENSUSCODE` is an 11-digit 2020 Census Tract GEOID matching all 375 Bexar County tracts in `economy-demographics/usda-food-access` and `economy-demographics/census-tracts-equity-variables`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- 1. Find buildings within ~150m of Downtown San Antonio / Alamo using bbox pruning
SELECT BUILD_ID, OCC_CLS, PRIM_OCC, PROP_ADDR, HEIGHT, SQFEET
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet')
WHERE bbox.xmax >= -98.4875 AND bbox.xmin <= -98.4847
  AND bbox.ymax >= 29.4247 AND bbox.ymin <= 29.4273
ORDER BY SQFEET DESC
LIMIT 15;

-- 2. Tallest buildings in Bexar County (height in meters & feet)
SELECT PROP_ADDR, PROP_CITY, OCC_CLS, PRIM_OCC,
       HEIGHT AS height_m, round(HEIGHT * 3.28084, 1) AS height_ft, SQFEET
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet')
WHERE HEIGHT IS NOT NULL
ORDER BY HEIGHT DESC
LIMIT 15;

-- 3. Building count & total roof area by occupancy class
SELECT OCC_CLS, count(*) AS buildings,
       round(sum(SQFEET) / 43560.0, 1) AS total_footprint_acres,
       round(avg(HEIGHT), 2) AS avg_height_m
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet')
GROUP BY OCC_CLS
ORDER BY buildings DESC;
```
