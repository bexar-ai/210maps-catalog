# VIA Metropolitan Transit Bus & Rapid Routes

**[Open in data browser](https://210maps.com/#/transportation/via-transit-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Public transit bus and VIA Primo rapid-corridor route geometries across San Antonio and Bexar County derived from VIA Metropolitan Transit's daily GTFS feed (`routes.txt`, `trips.txt`, and `shapes.txt`). Each feature represents one transit route dissolved across its active directional shapes with scheduled trip counts and route identifiers.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/via-transit-routes/via-transit-routes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `route_id` | `string` | GTFS unique route identifier assigned by VIA Metropolitan Transit. |
| `route_short_name` | `string` | Public-facing VIA route number or short code displayed on buses and signage. |
| `route_long_name` | `string` | Full VIA route name describing corridor or primary destinations. |
| `route_type` | `integer` | GTFS route_type code (3 = Bus). |
| `route_type_label` | `string` | Service tier derived from VIA route naming (VIA Primo Rapid, Express / Park & Ride, or Local Bus). |
| `route_color` | `string` | Official VIA route hex color from GTFS routes.txt. |
| `trip_count` | `integer` | Total scheduled trips across active service calendars in GTFS trips.txt. |
| `shape_count` | `integer` | Number of distinct directional/variant GTFS shape paths dissolved for this route. |
| `length_miles` | `double` | Total dissolved path length across active directional route shapes in miles (computed in EPSG:2278). |
| `geometry` | `string` | Feature geometry (MULTILINESTRING) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping transit coverage, frequent-corridor access, and walking-distance transit sheds around neighborhoods, schools, and job centers.
- Comparing VIA route service intensity (`trip_count`) against equity tracts, zoning districts, and sidewalk networks.

## Application Limitations & Inappropriate Uses

- Represents scheduled GTFS shapes and trip counts from the daily snapshot date, not real-time vehicle delays or temporary detours.
- Do not use static snapshots for live trip planning; consult VIA's live GTFS-Realtime feeds or trip planner for current schedules.

## Known Biases, Caveats & Data Preparation

- Derived from VIA's static GTFS feed (`google_transit.zip`), dissolving directional `shapes.txt` paths per `route_id` in WGS84 (`EPSG:4326`).
- `trip_count` reflects total scheduled trips across all service calendars present in `trips.txt` (weekday, Saturday, and Sunday combined).

## Official References & Provenance

- **Authoritative source page:** [https://www.viainfo.net/developer-resources/](https://www.viainfo.net/developer-resources/)
- **Producer:** [VIA Metropolitan Transit](https://www.viainfo.net/developer-resources/)
- **License / Terms:** `other` ([VIA Metropolitan Transit Developer's License Agreement](https://www.viainfo.net/developers-license-agreement/))
