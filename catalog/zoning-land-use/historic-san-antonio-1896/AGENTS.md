# AGENTS.md — Historic San Antonio Buildings (1896 Sanborn Archive)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/collection.json`
- **Upstream source:** `https://gis-bexar.opendata.arcgis.com/datasets/3197173a0dca4e3c8d2578e78d86ff45_0`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Native polygons stored in `EPSG:2278` (NAD83 / Texas South Central, US survey feet); mirrored from Bexar County GIS Open Data Hub.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "Page", "Remarks", "ColorCode", "BLDG_TYPE", "OWNER"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
