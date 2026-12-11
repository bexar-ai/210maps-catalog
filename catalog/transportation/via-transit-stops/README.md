# VIA Metropolitan Transit Stops

**[Open in data browser](https://210maps.com/#/transportation/via-transit-stops/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Active VIA Metropolitan Transit bus stops and transit centers across San Antonio and Bexar County derived from VIA's daily GTFS feed (`stops.txt` joined with `stop_times.txt`, `trips.txt`, and `routes.txt`). Each stop includes the routes served, route count, scheduled stop events, and wheelchair boarding status.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-stops/via-transit-stops.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `stop_id` | `string` | GTFS unique stop identifier assigned by VIA Metropolitan Transit. |
| `stop_code` | `string` | Public 5-digit VIA stop number posted on bus stop signs for SMS/phone arrival lookup. |
| `stop_name` | `string` | Intersection or landmark name of the VIA bus stop or transit center. |
| `stop_desc` | `string` | Additional stop location notes published in GTFS stops.txt. |
| `routes_served` | `string` | Comma-separated list of active VIA route numbers serving this stop. |
| `route_count` | `integer` | Number of distinct active VIA routes serving this stop. |
| `scheduled_departures` | `integer` | Total scheduled bus departures across active calendars in GTFS stop_times.txt. |
| `wheelchair_boarding` | `integer` | GTFS wheelchair_boarding code (0=no info, 1=accessible, 2=not accessible). |
| `wheelchair_label` | `string` | Human-readable wheelchair accessibility status decoded from GTFS stops.txt. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Measuring transit stop proximity from residences, schools, parks, and public libraries.
- Evaluating stop-level transit frequency (`scheduled_departures`) and ADA wheelchair accessibility across neighborhoods.

## Application Limitations & Inappropriate Uses

- Stop amenities (shelters, benches, lighting) are not published in standard GTFS; `wheelchair_boarding` reflects GTFS feed coding only.
- Scheduled stop departures combine all active calendars in the current GTFS snapshot.

## Known Biases, Caveats & Data Preparation

- Derived from VIA's daily GTFS feed in WGS84 (`EPSG:4326`); stops with null or out-of-region coordinates are excluded.

## Official References & Provenance

- **Authoritative source page:** [https://www.viainfo.net/developer-resources/](https://www.viainfo.net/developer-resources/)
- **Producer:** [VIA Metropolitan Transit](https://www.viainfo.net/developer-resources/)
- **License / Terms:** `other` ([VIA Metropolitan Transit Developer's License Agreement](https://www.viainfo.net/developers-license-agreement/))
