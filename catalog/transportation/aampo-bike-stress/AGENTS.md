# AGENTS.md — AAMPO Regional Bicycle Level of Traffic Stress (LTS)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/collection.json`
- **Upstream source:** `https://openmap-nexus-aampo.hub.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from AAMPO's `AAMPO_LTS/FeatureServer/0` and reprojected from Web Mercator (`EPSG:3857`) to WGS84 (`EPSG:4326`) for standard GeoParquet interoperability.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "FID", "POSTED_SPE", "SPEED", "LANES", "COUNT2010", "VOL_VC10"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
