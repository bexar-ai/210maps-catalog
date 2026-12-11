# AGENTS.md — SARA Watershed Master Plan Flood Damage Centers (Bexar County)

89 prioritized Flood Damage Center polygons across Bexar County identified by the San Antonio River Authority (SARA) Watershed Master Plan (WMP), documenting flooding sources, watershed assignments, recommended mitigation actions, and engineering study/project status.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/WMP_DamageCenters_PROD/FeatureServer/4`
- **Key attribute columns:** `DC_Name`, `FloodingSo`, `Watershed`, `Action`, `PrjctStat`, `area_acres`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Spatially filtered to polygons intersecting Bexar County (`WMP_DamageCenters_PROD` Layer 4).
- Some `Action` and `PrjctStat` cells are null where no active restudy note was recorded in SARA's feature service.

## Runnable Query Recipes

```sql
-- Damage centers summary by watershed and project status
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT Watershed, PrjctStat, count(*) AS centers, round(sum(area_acres), 1) AS acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet')
GROUP BY 1, 2
ORDER BY centers DESC;
```

```sql
-- Largest flood damage centers with recommended actions
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT DC_Name, FloodingSo, Watershed, Action, PrjctStat, area_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet')
ORDER BY area_acres DESC
LIMIT 20;
```

