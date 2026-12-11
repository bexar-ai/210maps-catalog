# AGENTS.md — TxDOT Annual Average Daily Traffic (AADT) Counts (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/collection.json`
- **Upstream source:** `https://gis-txdot.opendata.arcgis.com/datasets/d5f56ecd2b274b4d8dc3c2d6fe67d37_0`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Filtered to Bexar County (`CNTY_NM = 'Bexar'`) from TxDOT's statewide `TxDOT_AADT_Annuals_(Public_View)` FeatureServer and stored in WGS84 (`EPSG:4326`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "DIST_NBR", "DIST_NM", "CNTY_NBR", "CNTY_NM", "TRFC_STATN_ID", "CATEGORY"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
