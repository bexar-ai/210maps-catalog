# AGENTS.md — TxDOT National Bridge Inventory (SNBI) — Bexar County

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/collection.json`
- **Upstream source:** `https://gis-txdot.opendata.arcgis.com/datasets/8eed197947bd4936aff4eab4eda9d55e_0`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Filtered to Bexar County (`TXDOT_CNTY_DESC = 'BEXAR'`) from TxDOT's statewide `TxDOT_Bridges_SNBI` FeatureServer and stored in WGS84 (`EPSG:4326`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "ID01_BRDG_NBR", "ID02_BRDG_NM", "ID03_PREV_BRDG_NBR", "FACLTY_CARRD_BY_STRUC", "FEAT_CROSSED"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
