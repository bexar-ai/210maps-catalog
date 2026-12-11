# AGENTS.md — SARA River Parks, Paddling Trails & Mission Reach Access (Bexar County)

Unified San Antonio River Authority (SARA) river recreation dataset for Bexar County combining 9 river park polygons, 8 official paddling trail segments from SARA's enterprise GIS (`WPO/Paddling_Trails`), 45 Mission Reach trail segments, 9 kayak/canoe river access points, 4 Mission portals, and 45 trailhead parking, pavilion, restroom, and water fountain points.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/sara-river-parks-paddling.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/Park_Boundaries/FeatureServer/0`
- **Key attribute columns:** `feature_category`, `name`, `segment_or_subtype`, `difficulty`, `float_time`, `stream_miles`, `acreage`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Internal ArcGIS editor username fields (`created_user`, `last_edited_user`) were stripped during ingestion.
- Spatially filtered to Bexar County; downstream Wilson/Karnes/Goliad County SARA river parks are excluded.

## Runnable Query Recipes

```sql
-- List Bexar paddling trails with difficulty, float time, and river mileage
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT name, segment_or_subtype, difficulty, float_time, stream_miles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/sara-river-parks-paddling.parquet')
WHERE feature_category = 'Paddling Trail'
ORDER BY stream_miles DESC NULLS LAST;
```

```sql
-- Summary of SARA river parks and Mission Reach amenities
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT feature_category, segment_or_subtype, count(*) AS features
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/sara-river-parks-paddling.parquet')
GROUP BY 1, 2
ORDER BY 1, features DESC;
```

