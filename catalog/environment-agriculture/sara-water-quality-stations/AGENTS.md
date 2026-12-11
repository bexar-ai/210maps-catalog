# AGENTS.md — SARA Water Quality Monitoring Stations & Live River Telemetry (Bexar County)

All 157 San Antonio River Authority (SARA) surface water quality monitoring stations in Bexar County from `WQviewer_Stations_PROD`, enriched with live E. coli bacteria (CFU/100mL) and USGS stream discharge (cfs) snapshots from SARA's Current Conditions feed (7 stations with live telemetry, including 3 bacteria stations).

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/WQviewer_Stations_PROD/FeatureServer/0`
- **Key attribute columns:** `station_id`, `station_desc`, `watershed_name`, `waterbody_name`, `segment_id`, `station_type`, `live_ecoli_cfu_100ml`, `live_flow_cfs`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Filtered to Bexar County (`county_name = 'Bexar'` for the 157 WQ stations plus Bexar-intersecting USGS flow stations from `Current_Conditions_Flow_and_Bacteria`).
- Redundant upstream `latitude` and `longitude` columns are removed because `geometry` stores exact WGS84 coordinates in `EPSG:4326`.
- Stations marked `Historic` retain verified sampling coordinates for long-term trend lookups but are no longer actively sampled.

## Runnable Query Recipes

```sql
-- Preview stations with live bacteria or stream flow telemetry
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT station_id, station_desc, waterbody_name, live_ecoli_cfu_100ml, live_flow_cfs, live_updated_utc
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet')
WHERE has_live_telemetry
ORDER BY station_id;
```

```sql
-- Count stations by watershed and monitoring status
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT watershed_name, station_type, count(*) AS stations
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet')
GROUP BY 1, 2
ORDER BY stations DESC;
```

