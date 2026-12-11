# AGENTS.md — Bexar County Suburban Municipal Zoning (6 Live Cities)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/collection.json`
- **Upstream source:** `https://gis-bexar.opendata.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Harmonized in `EPSG:4326` from 6 municipal ArcGIS Online FeatureServices with explicit `municipality`, `source_layer`, and `source_url` provenance on every polygon.
- All residential owner names and mailing addresses present in upstream Selma and Von Ormy parcel-backed layers were strictly excluded prior to ingestion.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "municipality", "zone_code", "zone_label", "zone_category", "overlay", "area_acres"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
