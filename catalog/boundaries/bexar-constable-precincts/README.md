# Bexar County Constable Precincts & Office Locations

**[Open in data browser](https://210maps.com/#/boundaries/bexar-constable-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Official jurisdictional boundary polygons for Bexar County's four Constable Precincts (`Precinct 1` through `Precinct 4`), enriched with each precinct's public office address, coordinates (`office_lon`, `office_lat`), operating hours, switchboard telephone, and official website from `Constables/MapServer/0`. Bexar County Constables serve civil process, writs, evictions, and warrants alongside Justice of the Peace courts and provide traffic enforcement across their precincts.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-constable-precincts/bexar-constable-precincts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-constable-precincts/bexar-constable-precincts.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-constable-precincts/bexar-constable-precincts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Precinct` | `string` | Official Bexar County Constable Precinct label (`Precinct 1`–`Precinct 4`). |
| `precinct_number` | `integer` | Numeric Constable Precinct identifier (`1`–`4`). |
| `Constable` | `string` | Elected Bexar County Precinct Constable published in Bexar County GIS. |
| `office_address` | `string` | Enriched from `Constables/MapServer/0`: street address and suite of the Precinct Constable office. |
| `office_city` | `string` | Enriched from `Constables/MapServer/0`: municipality of the Constable office. |
| `office_state` | `string` | Two-letter state code (`TX`). |
| `office_zip` | `string` | Enriched from `Constables/MapServer/0`: 5-digit postal ZIP code of the Constable office. |
| `office_telephone` | `string` | Enriched from `Constables/MapServer/0`: public Bexar County Constable precinct office switchboard number. |
| `office_hours` | `string` | Enriched from `Constables/MapServer/0`: posted public office hours of operation. |
| `office_lon` | `double` | Enriched from `Constables/MapServer/0`: WGS84 longitude of the Precinct Constable office. |
| `office_lat` | `double` | Enriched from `Constables/MapServer/0`: WGS84 latitude of the Precinct Constable office. |
| `website` | `string` | Official Bexar County Constable Precinct webpage URL. |
| `area_sq_miles` | `double` | Precinct polygon area in square miles computed in native `EPSG:2278`. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Determining which Bexar County Constable Precinct serves civil process, warrants, or traffic enforcement at any Bexar County address.
- Providing the spatial backbone for joining TCOLE annual racial-profiling motor vehicle stop filings across all four Bexar County Constable offices.

## Application Limitations & Inappropriate Uses

- Elected Constable names and office hours reflect Bexar County GIS's published service and may change following county elections or facility relocations.
- Each precinct has one primary office coordinate attached; satellite substations or courtroom annexes are not separately geocoded.

## Known Biases, Caveats & Data Preparation

- Mirrored from `maps.bexar.org/arcgis/rest/services/Constables/MapServer/1` (4 precinct polygons) in native `EPSG:2278` and enriched via exact precinct join from `Constables/MapServer/0` (4 office points).
- Office coordinates (`office_lon`, `office_lat`) are projected to `EPSG:4326` for convenient web mapping while precinct geometries remain in native `EPSG:2278`.

## Official References & Provenance

- **Authoritative source page:** [https://maps.bexar.org/arcgis/rest/services/Constables/MapServer/1](https://maps.bexar.org/arcgis/rest/services/Constables/MapServer/1)
- **Producer:** [Bexar County GIS / Bexar County Constables](https://www.bexar.org/1634/Constables)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
