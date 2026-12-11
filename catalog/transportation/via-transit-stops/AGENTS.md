# AGENTS.md — VIA Metropolitan Transit Stops

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/collection.json`
- **Upstream source:** `https://www.viainfo.net/developer-resources/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Derived from VIA's daily GTFS feed in WGS84 (`EPSG:4326`); stops with null or out-of-region coordinates are excluded.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "stop_id", "stop_code", "stop_name", "stop_desc", "routes_served", "route_count"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
