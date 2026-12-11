# AGENTS.md — Edwards Aquifer Recharge, Contributing & Artesian Zones

Authoritative Edwards Aquifer Authority (EAA) regulatory hydrogeologic zone polygons covering the Contributing Zone, Recharge Zone, Contributing Zone within the Transition Zone, and Artesian Zone across Bexar County and the greater San Antonio–Austin Edwards Aquifer region.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/collection.json`
- **Upstream source:** `https://www.edwardsaquifer.org/wp-content/uploads/2025/12/AquiferZones-1.zip`
- **Key attribute columns:** `Name`, `Symbolize`, `LabelName`, `Acres`, `Sq_Ft`, `Sq_Miles`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Reprojected from upstream `EPSG:2278` (NAD83 / Texas South Central) into `EPSG:4326` (WGS84) for universal DuckDB-WASM spatial lookups while preserving exact upstream `Acres`, `Sq_Ft`, and `Sq_Miles` attributes.
- Covers the full multi-county Edwards Aquifer region (`[-100.56, 29.00, -97.84, 30.27]`) rather than clipping at the Bexar County line, preserving hydrologic continuity across the Hill Country contributing catchment.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "Name", "Symbolize", "LabelName", "Acres", "Sq_Ft", "Sq_Miles"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Total area in square miles by Edwards Aquifer hydrogeologic zone
SELECT Name, count(*) AS polygons, ROUND(SUM(Sq_Miles), 1) AS total_sq_miles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet')
GROUP BY Name
ORDER BY total_sq_miles DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
