# AGENTS.md — Schertz Police Department Patrol Beats & Regional Response Areas

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/collection.json`
- **Upstream source:** `https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/PD_ResponseAreas_Schertz/FeatureServer/0`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from City of Schertz AGOL (`PD_ResponseAreas_Schertz/FeatureServer/0`, 42 polygons) in `EPSG:4326`.
- ArcGIS internal staff edit-tracking columns (`Creator`, `Editor`, `CreationDate`, `EditDate`) were stripped during ingestion.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "UNIQUEID", "BEAT", "DISTRICT", "UNIQUEDESC", "JURISDICTION"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
