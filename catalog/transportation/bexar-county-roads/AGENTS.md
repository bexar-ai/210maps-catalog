# AGENTS.md — Bexar County Unincorporated Roads

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/collection.json`
- **Upstream source:** `https://gis-bexar.opendata.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Published by Bexar County Public Works (`maps.bexar.org/arcgis/rest/services/PW/CountyRoads/MapServer/0`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "SECT_ID", "ST_NM", "FROM_ST_NM", "TO_ST_NM", "SRVC_CNTR_"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bexar-county-roads/bexar-county-roads.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
