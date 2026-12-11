# AGENTS.md — VIA Metropolitan Transit Bus & Rapid Routes

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/collection.json`
- **Upstream source:** `https://www.viainfo.net/developer-resources/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Derived from VIA's static GTFS feed (`google_transit.zip`), dissolving directional `shapes.txt` paths per `route_id` in WGS84 (`EPSG:4326`).
- `trip_count` reflects total scheduled trips across all service calendars present in `trips.txt` (weekday, Saturday, and Sunday combined).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "route_id", "route_short_name", "route_long_name", "route_type", "route_type_label", "route_color"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
