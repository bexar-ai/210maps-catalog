# SARA Water Quality Monitoring Stations & Live River Telemetry (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-water-quality-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

All 157 San Antonio River Authority (SARA) surface water quality monitoring stations in Bexar County from `WQviewer_Stations_PROD`, enriched with live E. coli bacteria (CFU/100mL) and USGS stream discharge (cfs) snapshots from SARA's Current Conditions feed (7 stations with live telemetry, including 3 bacteria stations).

Covers 161 monitoring locations across the San Antonio River, Salado Creek, Leon Creek, Medina River, Cibolo Creek, and Martinez Creek watersheds, joining TCEQ segment IDs with SARA's live recreational bacteria and USGS flow gauges.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT watershed_name, station_type, count(*) AS stations,
       count(*) FILTER (WHERE has_live_telemetry) AS live_gauges
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet')
GROUP BY watershed_name, station_type
ORDER BY stations DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT s.station_id, s.station_desc, s.waterbody_name, s.live_ecoli_cfu_100ml, s.live_flow_cfs,
       w.Label AS sara_watershed
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-water-quality-stations/sara-water-quality-stations.parquet') s
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') w
  ON ST_Intersects(s.geometry, w.geometry)
WHERE s.has_live_telemetry
ORDER BY s.live_ecoli_cfu_100ml DESC NULLS LAST;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `station_id` | `string` | TCEQ/SARA monitoring station identifier (or `USGS-<site>` for standalone Bexar live stream gauges). |
| `station_desc` | `string` | Short geographic description of the creek, river, or road crossing monitoring location. |
| `station_type` | `string` | Monitoring status category (`Current`, `Historic`, or `Live USGS Flow`). |
| `watershed_name` | `string` | Major San Antonio River Basin watershed name (e.g., `San Antonio River`, `Medina River`, `Cibolo Creek`). |
| `subwatershed_name` | `string` | Subwatershed subdivision used by SARA Environmental Sciences. |
| `waterbody_name` | `string` | Named creek, river, or lake monitored at the station. |
| `segment_id` | `string` | TCEQ classified or unclassified stream segment identifier (e.g., `1911`, `1902A`). |
| `county_name` | `string` | Texas county name (`Bexar`). |
| `has_live_telemetry` | `boolean` | True when the station carries a live snapshot from SARA's `Current_Conditions_Flow_and_Bacteria` feed. |
| `usgs_station_id` | `string` | Paired 8-digit USGS NWIS stream gauge ID where co-located. |
| `live_ecoli_cfu_100ml` | `string` | Most recent E. coli bacteria concentration (CFU/100mL) captured at mirror time (Texas primary contact recreation criterion: 126 CFU/100mL geometric mean / 399 single sample). |
| `live_ecoli_collected` | `string` | Local sample collection date/time label reported by SARA ESD. |
| `live_precip_in` | `string` | Recent rainfall measurement reported alongside the bacteria reading. |
| `live_flow_cfs` | `double` | Most recent USGS stream discharge (cubic feet per second) at mirror time. |
| `live_flow_collected` | `string` | Local timestamp label for the USGS discharge reading. |
| `live_updated_utc` | `string` | UTC ISO-8601 timestamp when SARA's live feature service last refreshed the reading. |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Mapping active vs. historic surface water quality sampling coverage across Bexar County watersheds and TCEQ stream segments.
- Inspecting recreational E. coli bacteria and river discharge gauges along the Mission Reach, Museum Reach, and Olmos/Salado/Leon creeks.
- Linking TCEQ `segment_id` values to downstream ecological restoration, LOMR flood revisions, or stormwater runoff studies.

## Application Limitations & Inappropriate Uses

- Live E. coli (`live_ecoli_cfu_100ml`) and discharge (`live_flow_cfs`) columns are point-in-time snapshots from mirror time — never use a static snapshot for real-time swimming, kayaking, or flood-safety decisions. Check live conditions on SARA's River Conditions dashboard.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County (`county_name = 'Bexar'` for the 157 WQ stations plus Bexar-intersecting USGS flow stations from `Current_Conditions_Flow_and_Bacteria`).
- Redundant upstream `latitude` and `longitude` columns are removed because `geometry` stores exact WGS84 coordinates in `EPSG:4326`.
- Stations marked `Historic` retain verified sampling coordinates for long-term trend lookups but are no longer actively sampled.

## Official References & Provenance

- **Authoritative upstream source:** [SARA WQviewer_Stations_PROD FeatureServer Layer 0 (+ Current_Conditions_Flow_and_Bacteria)](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/WQviewer_Stations_PROD/FeatureServer/0)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/)
- **License:** `other` ([San Antonio River Authority Open Data / Texas Public Information Act](https://www.sariverauthority.org/data-hub/))
- [SARA Water Quality Data Viewer](https://www.sariverauthority.org/data-hub/) — Official San Antonio River Authority water quality & bacteria portal
- [SARA Current Conditions Flow & Bacteria Service](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/Current_Conditions_Flow_and_Bacteria/FeatureServer) — Live bacteria and USGS flow ArcGIS FeatureServer
