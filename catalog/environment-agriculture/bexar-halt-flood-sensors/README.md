# Bexar County HALT Flood Warning Sensors

**[Open in data browser](https://210maps.com/#/environment-agriculture/bexar-halt-flood-sensors/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Locations and reporting status of Bexar County's 93 High Water Alert Lifesaving Technology (HALT) automated low-water crossing flood warning sensors operated by Bexar County Public Works across creeks, rivers, and flood-prone roadways.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Active vs. offline HALT sensors and sample creek crossings
SELECT status, count(*) AS sensors, MIN(lastUpdated) AS oldest_report, MAX(lastUpdated) AS newest_report
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet')
GROUP BY status
ORDER BY status DESC;
```

### Spatial Join with SARA Major Watersheds

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT w.Label AS watershed, count(*) AS sensor_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/bexar-halt-flood-sensors/bexar-halt-flood-sensors.parquet') h
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') w
  ON ST_Intersects(h.geometry, w.geometry)
GROUP BY w.Label
ORDER BY sensor_count DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `objectid` | `integer` | ArcGIS sequential object identifier. |
| `id` | `integer` | Bexar County HALT gauge station numeric ID. |
| `name` | `string` | Low-water crossing road and creek intersection name (e.g., `Aviation Road @ Cibolo Creek`). |
| `lastUpdated` | `string` | Most recent telemetry heartbeat timestamp recorded in the upstream MapServer snapshot. |
| `status` | `integer` | Sensor reporting status flag at snapshot time (`1` = active/reporting, `0` = offline/stale). |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Mapping automated low-water crossing flood gauges along Bexar County creeks (`Cibolo`, `Culebra`, `Leon`, `Martinez`, `Medina`, `Salado`).
- Evaluating sensor coverage gaps by comparing HALT gauge placement against historic flood fatality locations (`flood-fatalities-bexar`) and FEMA floodways.
- Building emergency management dashboards and school/transit flood-routing risk overlays.

## Application Limitations & Inappropriate Uses

- This archive is a static snapshot of sensor locations and reporting timestamps at mirror time — NEVER rely on a cached catalog file for real-time road closures or active flash-flood warnings. Always check live conditions at [BexarFlood.org](https://www.bexarflood.org/).

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84). `status` is an integer indicator verified against `lastUpdated`: `1` = actively reporting on mirror date (87 sensors), `0` = offline / stale timestamp (6 sensors).
- `lastUpdated` is formatted as UTC/local timestamp string from the upstream Bexar MapServer.
- All 93 Bexar County Public Works HALT sensors sit in unincorporated Bexar County (outside City of San Antonio council district boundaries); join spatially against `environment-agriculture/sara-watersheds` or `boundaries/bexar-zip-codes` rather than `boundaries/council-districts`.

## Official References & Provenance

- **Authoritative upstream source:** [Bexar County GIS PW/HaltLocations MapServer Layer 0](https://maps.bexar.org/arcgis/rest/services/PW/HaltLocations/MapServer/0)
- **Producer:** [Bexar County Public Works](https://www.bexarflood.org/)
- **License:** `other` ([Bexar County Public Works / Flood Control Open GIS](https://www.bexar.org/725/Flood-Control))
- [BexarFlood.org — Live HALT Road Closure Map](https://www.bexarflood.org/) — Official real-time Bexar County & San Antonio low-water crossing alert portal
- [Bexar County Public Works Flood Control](https://www.bexar.org/725/Flood-Control) — County flood control engineering and HALT program overview
