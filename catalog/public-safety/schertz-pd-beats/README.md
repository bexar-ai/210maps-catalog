# Schertz Police Department Patrol Beats & Regional Response Areas

**[Open in data browser](https://210maps.com/#/public-safety/schertz-pd-beats/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Authoritative Computer-Aided Dispatch (CAD) police patrol beats and regional mutual-aid response polygons published by the City of Schertz GIS (`PD_ResponseAreas_Schertz`). Covers 33 Schertz Police Department primary beats organized into five patrol districts (`SZPD 1`–`SZPD 5`) spanning Bexar, Guadalupe, and Comal counties, plus 6 adjacent Cibolo Police Department mutual-aid districts (`CBPD 1`–`CBPD 6`) and 3 countywide mutual-aid response areas (Bexar, Comal, and Guadalupe counties).

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/schertz-pd-beats/schertz-pd-beats.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `UNIQUEID` | `integer` | City of Schertz GIS unique response-area identifier. |
| `BEAT` | `integer` | Numeric Schertz CAD police reporting beat code (e.g., `501`–`510` in Schertz; county FIPS codes for mutual-aid counties). |
| `DISTRICT` | `integer` | Numeric police reporting district (`1`–`6` for municipal sectors; county FIPS `48029`/`48091`/`48187` for Bexar/Comal/Guadalupe mutual aid). |
| `UNIQUEDESC` | `string` | Human-readable patrol beat or mutual-aid response zone description. |
| `JURISDICTION` | `string` | Primary policing jurisdiction (`Schertz`, `Cibolo`, `Bexar`, `Comal`, or `Guadalupe`). |
| `PDDISTRICT` | `string` | CAD patrol district grouping (`SZPD 1`–`SZPD 5`, `CBPD 1`–`CBPD 6`, `XPDB 1`, `XPDC 1`, `XPDG 1`). |
| `response_tier` | `string` | Derived operational classification (`Schertz PD Primary Beat`, `Cibolo PD Mutual Aid`, or `County Mutual Aid`). |
| `area_sq_miles` | `double` | Response polygon area in square miles computed in `EPSG:2278`. |
| `geometry` | `string` | Feature geometry (MULTIPOLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping suburban municipal police patrol sector granularity in northeast Bexar County and the I-35 / FM 3009 Schertz-Cibolo corridor.
- Overlaying Schertz PD beats with `bexar-child-safety-zones`, `bcso-patrol-districts`, and `aampo-severe-crashes`.

## Application Limitations & Inappropriate Uses

- Includes three large county-level mutual-aid CAD polygons (`Bexar`, `Comal`, `Guadalupe`) alongside municipal beats; filter `JURISDICTION = 'Schertz'` for strict city patrol limits.
- Schertz straddles Bexar, Guadalupe, and Comal counties, so municipal beats extend northeast beyond the Bexar County line.

## Known Biases, Caveats & Data Preparation

- Mirrored from City of Schertz AGOL (`PD_ResponseAreas_Schertz/FeatureServer/0`, 42 polygons) in `EPSG:4326`.
- ArcGIS internal staff edit-tracking columns (`Creator`, `Editor`, `CreationDate`, `EditDate`) were stripped during ingestion.

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/PD_ResponseAreas_Schertz/FeatureServer/0](https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/PD_ResponseAreas_Schertz/FeatureServer/0)
- **Producer:** [City of Schertz Police Department / City of Schertz GIS](https://www.schertz.com/169/Police-Department)
- **License / Terms:** `other` ([City of Schertz Public GIS Open Data](https://www.schertz.com/))
