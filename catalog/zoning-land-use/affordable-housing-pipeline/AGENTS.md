# AGENTS.md — Neighborhood & Housing Services (NHSD) Affordable Housing Pipeline

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/collection.json`
- **Upstream source:** `https://www.sa.gov/Directory/Departments/NHSD`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from CoSA's public `NHSDPipeline_Geocoded_PROD` FeatureServer (`services.arcgis.com/g1fRTDLeMgspWrYp`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "RecordNumber", "Last_Update_Date", "Lastest_Contributor", "Development_Name", "Developer"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
