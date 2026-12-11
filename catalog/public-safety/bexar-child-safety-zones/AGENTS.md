# AGENTS.md — Northeast Bexar Suburban Child Safety Zones (Schertz & Universal City)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/collection.json`
- **Upstream source:** `https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/New_Child_Safety_Zones_WFL1/FeatureServer/1`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Harmonized in `EPSG:4326` from Schertz (`New_Child_Safety_Zones_WFL1/FeatureServer/1`, 113 polygons) and Universal City (`Child_Safe_Zones_Child_Sites/FeatureServer/0`, 41 polygons) with explicit `municipality`, `source_agency`, `source_layer`, and `source_url` tags on every polygon.
- To protect private resident privacy, individual homeowner names and residential street addresses on licensed home-based day-care sites (14 in Schertz, 2 in Universal City) were redacted to `Registered Home Day-Care` with `address = null`; ArcGIS staff edit-tracking fields (`Creator`, `Editor`) were also stripped.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "site_name", "zone_category", "statutory_basis", "address", "municipality", "source_agency"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
