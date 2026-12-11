# Bexar County Watershed Boundaries (USGS WBD HUC12)

**[Open in data browser](https://210maps.com/#/environment-agriculture/txgio-wbd-watersheds/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for HUC hierarchy keys, area conventions, and tested DuckDB queries.

## Overview

The USGS Watershed Boundary Dataset (WBD) defines a seamless, hierarchical hydrologic unit framework across the United States. This collection mirrors TxGIO's 2024 Texas WBD File Geodatabase (`wbd-huc_48_hydro.zip`), clipped to the Bexar County boundary. All 46 HUC12 subwatersheds intersecting Bexar County are included and enriched with their parent HUC10 watershed and HUC8 subbasin names (`Upper San Antonio`, `Lower San Antonio`, `Medina`, `Cibolo`, and `Atascosa`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/txgio-wbd-watersheds.parquet')) = 0 -->

## Quick Start

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT huc8_name, count(*) AS subwatersheds, round(sum(bexar_acres), 1) AS total_bexar_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/txgio-wbd-watersheds.parquet')
GROUP BY huc8_name
ORDER BY total_bexar_acres DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `huc12` | `string` | 12-digit USGS Hydrologic Unit Code identifying the subwatershed. |
| `name` | `string` | Official USGS Geographic Names Information System (GNIS) name of the HUC12 subwatershed. |
| `huc10` | `string` | 10-digit parent USGS Hydrologic Unit Code (watershed), joined from WBD HUC10 layer. |
| `huc10_name` | `string` | Official name of the parent HUC10 watershed. |
| `huc8` | `string` | 8-digit parent USGS Hydrologic Unit Code (subbasin), joined from WBD HUC8 layer. |
| `huc8_name` | `string` | Official name of the parent HUC8 subbasin (`Upper San Antonio`, `Lower San Antonio`, `Medina`, `Cibolo`, `Atascosa`). |
| `hutype` | `string` | USGS hydrologic unit type code (`S` = Standard, `M` = Frontal/Multiple outlet, `C` = Closed basin, `F` = Frontal). |
| `humod` | `string` | Hydrologic unit modification code describing human alterations (e.g., `NM` = No Modifications, `AD` = Artificial Drainage). |
| `tohuc` | `string` | Downstream 12-digit HUC receiving surface drainage from this subwatershed. |
| `states` | `string` | Two-letter state abbreviation(s) intersecting the full unclipped HUC12 unit. |
| `areaacres` | `double` | Total area of the full unclipped USGS HUC12 subwatershed in acres. |
| `areasqkm` | `double` | Total area of the full unclipped USGS HUC12 subwatershed in square kilometers. |
| `bexar_acres` | `double` | Area of the clipped subwatershed polygon inside Bexar County in acres (computed in `EPSG:2278`). |
| `bexar_sqkm` | `double` | Area of the clipped subwatershed polygon inside Bexar County in square kilometers. |
| `noncontributingareaacres` | `double` | Non-contributing drainage area of the full HUC12 unit in acres. |
| `noncontributingareasqkm` | `double` | Non-contributing drainage area of the full HUC12 unit in square kilometers. |
| `sourceoriginator` | `string` | Authoritative agency originating the watershed delineation (e.g., USDA NRCS / USGS). |
| `loaddate` | `string` | Date the feature was loaded into the USGS National Hydrography / WBD database (`YYYY-MM-DD`). |
| `geometry` | `string` | Feature geometry (Polygon/MultiPolygon) in WGS 84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling row-group pruning. |

## Suggested Uses

- Assigning San Antonio properties, flood gauges, and 311 drainage complaints to their governing creek subwatershed (HUC12) and river basin (HUC8).
- Tracing upstream-to-downstream surface runoff paths using the `huc12` -> `tohuc` directed graph.
- Joining hydrological boundaries with FEMA NFHL floodplains, Edwards Aquifer zones, and USGS/SARA stream data.

## Application Limitations & Inappropriate Uses

- Polygons are clipped to Bexar County; `areaacres` and `areasqkm` reflect the full unclipped USGS HUC12 drainage basin, whereas `bexar_acres` and `bexar_sqkm` measure only the portion inside Bexar County.
- Not a site-scale stormwater engineering model; local drainage delineation must use high-resolution LiDAR terrain and City of San Antonio / SARA hydraulic models.

## Known Biases, Caveats & Data Preparation

- Source geometries were originally stored in compound CRS `NAD83 + NAVD88` (3D); converted to 2D WGS 84 (`EPSG:4326`), validated with `make_valid`, clipped to Bexar County, Hilbert-sorted, and written as GeoParquet 1.1 with `bbox` covering (`ZSTD`, `ROW_GROUP_SIZE=8192`).
- Parent `huc8`, `huc8_name`, `huc10`, and `huc10_name` attributes were joined from the sibling HUC8 and HUC10 layers inside the same TxGIO WBD 2024 File Geodatabase.

## Official References & Provenance

- **Authoritative source:** [TxGIO Watershed Boundary Dataset (2024)](https://data.geographic.texas.gov/collection/?c=a3246604-801d-438e-a200-f97976a83659)
- **Direct archive:** `https://data.geographic.texas.gov/a3246604-801d-438e-a200-f97976a83659/resources/wbd-huc_48_hydro.zip`
- **Producer:** Texas Geographic Information Office (TxGIO) / USGS National Hydrography
- **License:** `CC0-1.0` (Public Domain)
