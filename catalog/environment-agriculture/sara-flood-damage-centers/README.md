# SARA Watershed Master Plan Flood Damage Centers (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-flood-damage-centers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

89 prioritized Flood Damage Center polygons across Bexar County identified by the San Antonio River Authority (SARA) Watershed Master Plan (WMP), documenting flooding sources, watershed assignments, recommended mitigation actions, and engineering study/project status.

Highlights recurring flood-impact clusters prioritized for drainage capital improvements, restudies, and Regional Flood Planning Group (Region 12 San Antonio) mitigation funding.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT Watershed, count(*) AS damage_centers, round(sum(area_acres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet')
GROUP BY Watershed
ORDER BY damage_centers DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT d.DC_Name, d.FloodingSo, d.Watershed, d.PrjctStat, count(s.*) AS floodplain_structures
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-flood-damage-centers/sara-flood-damage-centers.parquet') d
LEFT JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet') s
  ON ST_Intersects(d.geometry, s.geometry)
GROUP BY 1, 2, 3, 4
ORDER BY floodplain_structures DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | Upstream ArcGIS sequential feature identifier. |
| `DC_Name` | `string` | SARA Watershed Master Plan Damage Center code (e.g., `SA25`, `LC12`). |
| `FloodingSo` | `string` | Primary creek, tributary, or drainage channel causing localized flood risk. |
| `Watershed` | `string` | Major Bexar County watershed name (e.g., `Upper San Antonio`, `Salado`, `Leon`, `Medina`, `Cibolo`). |
| `CountyName` | `string` | County jurisdiction (`Bexar County`). |
| `Action` | `string` | Recommended mitigation, structural review, or finished-floor elevation action. |
| `PrjctStat` | `string` | Watershed Master Plan restudy or capital project tracking status. |
| `A14_WMP_DC` | `string` | Indicator of inclusion in the 2014/legacy Watershed Master Plan damage center inventory (`Yes`/`No`). |
| `area_acres` | `double` | Damage center polygon area in acres computed in `EPSG:2278`. |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Prioritizing neighborhood flood-mitigation investments alongside `structures-in-floodplain` and `flood-fatalities-bexar`.
- Comparing Watershed Master Plan restudy status (`PrjctStat`) across Upper San Antonio, Salado, Leon, and Cibolo watersheds.
- Overlaying flood damage centers with residential parcels and low-water crossing HALT gauges.

## Application Limitations & Inappropriate Uses

- Damage center polygons represent planning-level flood concentration zones from SARA's Watershed Master Plan, not regulatory FEMA flood insurance zones.
- Absence of a damage center polygon does not indicate zero flood risk — always consult `fema-floodplains` and local drainage studies.

## Known Biases, Caveats & Data Preparation

- Spatially filtered to polygons intersecting Bexar County (`WMP_DamageCenters_PROD` Layer 4).
- Some `Action` and `PrjctStat` cells are null where no active restudy note was recorded in SARA's feature service.

## Official References & Provenance

- **Authoritative upstream source:** [SARA WMP_DamageCenters_PROD FeatureServer Layer 4](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/WMP_DamageCenters_PROD/FeatureServer/4)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/)
- **License:** `other` ([San Antonio River Authority Public Engineering GIS Data](https://www.sariverauthority.org/data-hub/))
- [SARA Watershed Master Planning](https://www.sariverauthority.org/floodplain-management/) — SARA regional flood planning and watershed engineering
- [Texas Water Development Board — Region 12 San Antonio Flood Planning](https://www.twdb.texas.gov/flood/planning/regions/region12/index.asp) — Regional flood plan context for Bexar County damage centers
