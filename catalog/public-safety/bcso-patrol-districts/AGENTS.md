# AGENTS.md — Bexar County Sheriff's Office (BCSO) Patrol Districts & Sections

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/collection.json`
- **Upstream source:** `https://services1.arcgis.com/8onVmslF2KXErTHT/arcgis/rest/services/BCSOResponseDistricts/FeatureServer/0`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from Bexar County GIS `BCSOResponseDistricts/FeatureServer/0` (22 polygons) and enriched with `BCSO_Sections/FeatureServer/0` (5 patrol sectors) in `EPSG:4326`.
- Redundant zero-filled `Color` and duplicate Web Mercator area/length system fields were dropped; `section_area_sq_miles` was computed in `EPSG:2278`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Name", "Nick_Name", "Code", "External_K", "Battalion", "Section_"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
