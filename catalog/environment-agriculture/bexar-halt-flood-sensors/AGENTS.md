# AGENTS.md — Bexar County HALT Flood Warning Sensors

Locations and reporting status of Bexar County's 93 High Water Alert Lifesaving Technology (HALT) automated low-water crossing flood warning sensors operated by Bexar County Public Works across creeks, rivers, and flood-prone roadways.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/collection.json`
- **Upstream source:** `https://maps.bexar.org/arcgis/rest/services/PW/HaltLocations/MapServer/0`
- **Key attribute columns:** `id`, `name`, `lastUpdated`, `status`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84). `status` is an integer indicator verified against `lastUpdated`: `1` = actively reporting on mirror date (87 sensors), `0` = offline / stale timestamp (6 sensors).
- `lastUpdated` is formatted as UTC/local timestamp string from the upstream Bexar MapServer.
- All 93 Bexar County Public Works HALT sensors sit in unincorporated Bexar County (outside City of San Antonio council district boundaries); join spatially against `environment-agriculture/sara-watersheds` rather than `boundaries/council-districts`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "id", "name", "lastUpdated", "status"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Active vs. offline HALT sensors and sample creek crossings
SELECT status, count(*) AS sensors, MIN(lastUpdated) AS oldest_report, MAX(lastUpdated) AS newest_report
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet')
GROUP BY status
ORDER BY status DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against SARA Major Watersheds (both EPSG:4326)
SELECT w.Label AS watershed, count(*) AS sensor_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet') h
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') w
  ON ST_Intersects(h.geometry, w.geometry)
GROUP BY w.Label
ORDER BY sensor_count DESC;
```
