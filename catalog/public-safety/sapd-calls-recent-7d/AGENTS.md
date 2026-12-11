# AGENTS.md — SAPD Calls for Service — Rolling 7-Day Geocoded Points

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/collection.json`
- **Upstream source:** `https://www.sa.gov/Directory/Departments/SAPD/Transparency-Open-Data`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from CoSA's public `CFS_SAPD_7Days` FeatureServer (`services.arcgis.com/g1fRTDLeMgspWrYp`). Any sensitive phone/caller columns if ever added upstream are stripped during ingestion.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "CADID", "ResponseDate", "IncidentNumber", "Category", "Color"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-recent-7d/sapd-calls-recent-7d.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
