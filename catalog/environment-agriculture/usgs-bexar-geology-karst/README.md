# USGS Geologic Atlas (1:250K), Balcones Fault Zone & Carbonate Karst (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usgs-bexar-geology-karst/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Unified Bexar County bedrock geology, structural fault, and karst dataset combining 473 USGS/BEG Geologic Atlas of Texas (1:250,000) rock unit polygons enriched with full `tblRockUnit250K` formation names and lithologies, 141 Balcones Fault Zone lines, and 110 TPWD/USGS Carbonate Karst polygons.

Captures the defining geological divide of San Antonio: fractured Cretaceous Edwards and Glen Rose karst limestones north of the Balcones Escarpment transitioning sharply across the Balcones Fault Zone into expansive Navarro, Taylor, and Midway marine clays and Wilcox/Carrizo sand aquifers across central and south Bexar County.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT feature_layer, map_category, count(*) AS features
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet')
GROUP BY 1, 2
ORDER BY 1, features DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT unit_code, unit_name, geologic_period, lithology_or_desc
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet')
WHERE feature_layer = 'geologic_unit'
  AND bbox.xmin <= -98.4936 AND bbox.xmax >= -98.4936
  AND bbox.ymin <= 29.4241 AND bbox.ymax >= 29.4241
  AND ST_Intersects(geometry, ST_Point(-98.4936, 29.4241));
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `feature_layer` | `string` | Source layer discriminator (`geologic_unit`, `carbonate_karst`, or `balcones_fault`). |
| `map_category` | `string` | Curated Bexar County geologic/karst thematic category used for map styling and quick filtering. |
| `unit_code` | `string` | USGS/BEG geologic unit symbol (e.g., `Ked`, `Kau`, `Kgr`, `Qal`), SGMC karst link, or fault code. |
| `unit_name` | `string` | Full geologic formation name joined from `tblRockUnit250K` (e.g., `Edwards Limestone`, `Austin Chalk`, `Navarro Group and Marlbrook Marl`). |
| `geologic_period` | `string` | Geologic period/age (e.g., `Cretaceous`, `Quaternary`, `Paleocene`, `Eocene`). |
| `geologic_group` | `string` | Stratigraphic group/series or EPA Level III ecoregion for karst features. |
| `lithology_or_desc` | `string` | Official BEG/USGS lithologic description (rock types, chert/fossil notes, thickness) or karst host rock types. |
| `karst_type` | `string` | USGS National Karst Map carbonate karst classification (`carbonate_karst` rows only). |
| `fault_type` | `string` | Mapped fault certainty/style (`balcones_fault` rows only). |
| `source_service` | `string` | Exact originating ArcGIS MapServer layer. |
| `geometry` | `string` | Feature geometry (Mixed (Polygon, LineString)) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Evaluating bedrock geology, expansive-clay hazard corridors (Navarro/Taylor/Midway), and Edwards Aquifer karst outcrop boundaries.
- Mapping Balcones Fault Zone structural traces (`feature_layer = 'balcones_fault'`) alongside springs, caves, and endangered karst habitat.
- Joining subsurface formation descriptions (`lithology_or_desc`) onto parcels, geotechnical studies, and water well logs.

## Application Limitations & Inappropriate Uses

- Compiled at 1:250,000 regional map scale (USGS/BEG Geologic Atlas of Texas) — formation contacts and fault lines are generalized and MUST NOT substitute for site-specific geotechnical borings or TCEQ geologic assessments on the Edwards Aquifer Recharge Zone.
- Contains both `Polygon` (`geologic_unit`, `carbonate_karst`) and `LineString` (`balcones_fault`) features, and `carbonate_karst` polygons intentionally overlap underlying `geologic_unit` polygons — filter by `feature_layer` before computing areas.

## Known Biases, Caveats & Data Preparation

- Joined `RockUnitPoly250K` with MapServer Table 12 (`tblRockUnit250K`) on `ROCKUNIT_ID` to surface full human-readable formation names and lithologies.
- Spatially filtered to features intersecting the official Bexar County boundary.

## Official References & Provenance

- **Authoritative upstream source:** [USGS Geologic Database of Texas 1:250K MapServer (Layers 4, 10 & Table 12) + TPWD TXKarst Layer 14](https://txgeo.usgs.gov/arcgis/rest/services/GDT/GeologicDatabaseOfTexas250K/MapServer)
- **Producer:** [U.S. Geological Survey (USGS) / UT Bureau of Economic Geology / TPWD](https://txgeo.usgs.gov/arcgis/rest/services/GDT/GeologicDatabaseOfTexas250K/MapServer)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (USGS) / Texas State Public Data (TPWD)](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits))
- [USGS Geologic Database of Texas (1:250K)](https://txgeo.usgs.gov/arcgis/rest/services/GDT/GeologicDatabaseOfTexas250K/MapServer) — Authoritative USGS/BEG Texas 1:250K geology service
- [TPWD / USGS Texas Karst MapServer](https://tpwd.texas.gov/arcgis/rest/services/Wildlife/TXKarst_USGS/MapServer/14) — Carbonate karst polygons in Texas
