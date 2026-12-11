# Bexar County Sheriff's Office (BCSO) Patrol Districts & Sections

**[Open in data browser](https://210maps.com/#/public-safety/bcso-patrol-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Authoritative Bexar County Sheriff's Office (BCSO) operational patrol response districts (22 polygons) enriched with parent BCSO patrol sector metadata (`ALPHA`, `BRAVO`, `CHARLIE`, `DELTA`, and `SAN ANTONIO` secondary mutual-aid sectors) from `BCSO_Sections`. Defines unincorporated county patrol territories and CAD response codes (`A10`–`D40`, `AS`–`DS`) complementing City of San Antonio Police Department (SAPD) service areas.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-patrol-districts/bcso-patrol-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Name` | `string` | BCSO CAD patrol response district short identifier (e.g., `A10`, `B20`, `C10`, `D30`, `AS`). |
| `Nick_Name` | `string` | Human-readable patrol response district name (e.g., `Alpha_10`, `Bravo_Secondary`). |
| `Code` | `string` | BCSO dispatch zone code (e.g., `AL010`, `BR020`, `CH010`, `DE030`). |
| `External_K` | `string` | External CAD system routing key for the patrol district. |
| `Battalion` | `string` | BCSO patrol battalion code (`ALPHA`, `BRAVO`, `CHAR`, `DELTA`, or `CNTRL`). |
| `Section_` | `string` | Parent BCSO patrol sector from `BCSO_Sections` (`ALPHA`, `BRAVO`, `CHARLIE`, `DELTA`, or `SAN ANTONIO`). |
| `Sort_Order` | `integer` | CAD dispatch display sort priority order. |
| `Active` | `integer` | Active operational flag from BCSO GIS (`1` = active). |
| `Area_Miles` | `double` | Response district area in square miles. |
| `section_primary_unit` | `string` | Enriched from `BCSO_Sections`: primary patrol unit identifier for the parent sector. |
| `section_battalion` | `string` | Enriched from `BCSO_Sections`: parent sector battalion designation. |
| `section_area_sq_miles` | `double` | Enriched from `BCSO_Sections`: total area of the parent patrol sector in square miles (`EPSG:2278`). |
| `section_district_count` | `integer` | Derived count of BCSO response districts within the parent patrol sector. |
| `patrol_role` | `string` | Derived operational tier (`Primary Unincorporated Patrol` vs `San Antonio Secondary / Mutual Aid`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Joining rolling 30-day `bcso-incidents-30d` CAD calls to authoritative BCSO patrol districts and parent Alpha/Bravo/Charlie/Delta sectors.
- Comparing unincorporated Bexar County Sheriff patrol footprints against SAPD service areas, suburban municipal PDs, and Bexar County Emergency Services Districts.

## Application Limitations & Inappropriate Uses

- Operational CAD patrol boundaries reflect Bexar County GIS's current published service and may be adjusted dynamically during major incidents or shift realignments.
- The four `SAN ANTONIO` secondary polygons (`AS`, `BS`, `CS`, `DS`) denote mutual-aid / county-facility zones inside San Antonio city limits where SAPD holds primary municipal jurisdiction.

## Known Biases, Caveats & Data Preparation

- Mirrored from Bexar County GIS `BCSOResponseDistricts/FeatureServer/0` (22 polygons) and enriched with `BCSO_Sections/FeatureServer/0` (5 patrol sectors) in `EPSG:4326`.
- Redundant zero-filled `Color` and duplicate Web Mercator area/length system fields were dropped; `section_area_sq_miles` was computed in `EPSG:2278`.

## Official References & Provenance

- **Authoritative source page:** [https://services1.arcgis.com/8onVmslF2KXErTHT/arcgis/rest/services/BCSOResponseDistricts/FeatureServer/0](https://services1.arcgis.com/8onVmslF2KXErTHT/arcgis/rest/services/BCSOResponseDistricts/FeatureServer/0)
- **Producer:** [Bexar County Sheriff's Office (BCSO) / Bexar County GIS](https://www.bexar.org/720/Sheriffs-Office)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
