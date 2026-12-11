# AGENTS.md — SARA Major Watersheds (San Antonio River Basin)

Boundaries of the 6 major San Antonio River Authority (SARA) watershed master-planning basins — Upper San Antonio, Lower San Antonio, Salado, Leon, Medina, and Cibolo — derived from USGS HUC-8 and HUC-10 Watershed Boundary Dataset polygons.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/arcgis/rest/services/sara_watersheds_cloud/FeatureServer/0`
- **Key attribute columns:** `HUC_89`, `Label`, `AREA_ACRES`, `AREA_SQMI`, `HUC_10`, `Shape_Leng`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84) covering the full 4,193 sq. mi. San Antonio River Basin.
- `HUC_10` is `0` on the 4 HUC-8 watersheds (`Lower San Antonio`, `Medina`, `Cibolo`, `Upper San Antonio`?) and populated (`121003010`/`121003020`) on HUC-10 sub-basins; check `HUC_89` for the 8-digit hydrologic unit code.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "HUC_89", "Label", "AREA_ACRES", "AREA_SQMI", "HUC_10", "Shape_Leng"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- All 6 SARA major watersheds ranked by square miles
SELECT Label, HUC_89, AREA_SQMI, AREA_ACRES
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet')
ORDER BY AREA_SQMI DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
