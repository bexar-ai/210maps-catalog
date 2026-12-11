# AGENTS.md — Joint Base San Antonio (JBSA) Military Compatibility, Dark-Sky & AICUZ Zones

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/collection.json`
- **Upstream source:** `https://gis-bexar.opendata.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Unified from 13 live no-token ArcGIS REST layers and stored in `EPSG:4326` with explicit `source_agency`, `source_layer`, and `source_url` provenance on every polygon.
- Universal City's JBSA-Randolph `AICUZ_APZs` and `AICUZ_ClearZones` are published upstream as closed boundary polylines and were polygonized cleanly with `shapely.polygonize` into valid polygons.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "zone_name", "zone_code", "zone_category", "installation", "buffer_miles", "ordinance_status"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
