# AGENTS.md — AAMPO Transportation Improvement Program (TIP 2027–2030) & MTP Projects

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/collection.json`
- **Upstream source:** `https://openmap-nexus-aampo.hub.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from AAMPO's `TIP_2027_2030_MTP/FeatureServer/0` in `EPSG:4326`; spans the multi-county AAMPO study area (Bexar, Comal, Guadalupe, Kendall).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "MPO_NUM", "TOTAL_PROJECT", "FisYear", "YEAR", "TYPE_OF_WORK"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
