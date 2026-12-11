# TxDOT Annual Average Daily Traffic (AADT) Counts (Bexar County)

**[Open in data browser](https://210maps.com/#/transportation/txdot-traffic-counts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Texas Department of Transportation (TxDOT) Annual Average Daily Traffic (AADT) count stations in Bexar County, including multi-year historical traffic volumes across state highways, loops, interstates, and major arterial corridors.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-traffic-counts/txdot-traffic-counts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `DIST_NBR` | `integer` | Upstream field `DIST_NBR` (`BIGINT`); no separate upstream field definition published. |
| `DIST_NM` | `string` | Upstream field `DIST_NM` (`VARCHAR`); no separate upstream field definition published. |
| `CNTY_NBR` | `integer` | Upstream field `CNTY_NBR` (`BIGINT`); no separate upstream field definition published. |
| `CNTY_NM` | `string` | Upstream field `CNTY_NM` (`VARCHAR`); no separate upstream field definition published. |
| `TRFC_STATN_ID` | `string` | Upstream field `TRFC_STATN_ID` (`VARCHAR`); no separate upstream field definition published. |
| `CATEGORY` | `string` | Upstream field `CATEGORY` (`VARCHAR`); no separate upstream field definition published. |
| `ACTIVE` | `integer` | Upstream field `ACTIVE` (`BIGINT`); no separate upstream field definition published. |
| `AADT_RPT_YEAR` | `integer` | Upstream field `AADT_RPT_YEAR` (`BIGINT`); no separate upstream field definition published. |
| `AADT_RPT_QTY` | `integer` | AADT 2025 (upstream field `AADT_RPT_QTY`). |
| `AADT_RPT_HIST_01_QTY` | `double` | AADT 2024 (upstream field `AADT_RPT_HIST_01_QTY`). |
| `AADT_RPT_HIST_02_QTY` | `double` | AADT 2023 (upstream field `AADT_RPT_HIST_02_QTY`). |
| `AADT_RPT_HIST_03_QTY` | `double` | AADT 2022 (upstream field `AADT_RPT_HIST_03_QTY`). |
| `AADT_RPT_HIST_04_QTY` | `double` | AADT 2021 (upstream field `AADT_RPT_HIST_04_QTY`). |
| `AADT_RPT_HIST_05_QTY` | `double` | AADT 2020 (upstream field `AADT_RPT_HIST_05_QTY`). |
| `AADT_RPT_HIST_06_QTY` | `double` | AADT 2019 (upstream field `AADT_RPT_HIST_06_QTY`). |
| `AADT_RPT_HIST_07_QTY` | `double` | AADT 2018 (upstream field `AADT_RPT_HIST_07_QTY`). |
| `AADT_RPT_HIST_08_QTY` | `double` | AADT 2017 (upstream field `AADT_RPT_HIST_08_QTY`). |
| `AADT_RPT_HIST_09_QTY` | `double` | AADT 2016 (upstream field `AADT_RPT_HIST_09_QTY`). |
| `AADT_RPT_HIST_10_QTY` | `double` | AADT 2015 (upstream field `AADT_RPT_HIST_10_QTY`). |
| `AADT_RPT_HIST_11_QTY` | `double` | AADT 2014 (upstream field `AADT_RPT_HIST_11_QTY`). |
| `AADT_RPT_HIST_12_QTY` | `double` | AADT 2013 (upstream field `AADT_RPT_HIST_12_QTY`). |
| `AADT_RPT_HIST_13_QTY` | `double` | AADT 2012 (upstream field `AADT_RPT_HIST_13_QTY`). |
| `AADT_RPT_HIST_14_QTY` | `double` | AADT 2011 (upstream field `AADT_RPT_HIST_14_QTY`). |
| `AADT_RPT_HIST_15_QTY` | `double` | AADT 2010 (upstream field `AADT_RPT_HIST_15_QTY`). |
| `AADT_RPT_HIST_16_QTY` | `double` | AADT 2009 (upstream field `AADT_RPT_HIST_16_QTY`). |
| `AADT_RPT_HIST_17_QTY` | `double` | AADT 2008 (upstream field `AADT_RPT_HIST_17_QTY`). |
| `AADT_RPT_HIST_18_QTY` | `double` | AADT 2007 (upstream field `AADT_RPT_HIST_18_QTY`). |
| `AADT_RPT_HIST_19_QTY` | `double` | AADT 2006 (upstream field `AADT_RPT_HIST_19_QTY`). |
| `ON_ROAD` | `string` | Upstream field `ON_ROAD` (`VARCHAR`); no separate upstream field definition published. |
| `COUNT_CYCLE` | `integer` | Upstream field `COUNT_CYCLE` (`BIGINT`); no separate upstream field definition published. |
| `LATITUDE` | `double` | Upstream field `LATITUDE` (`DOUBLE`); no separate upstream field definition published. |
| `LONGITUDE` | `double` | Upstream field `LONGITUDE` (`DOUBLE`); no separate upstream field definition published. |
| `OBJECTID_1` | `integer` | ArcGIS internal sequential object identifier. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Analyzing traffic volume growth on I-10, I-35, I-37, Loop 410, Loop 1604, and major San Antonio arterials.
- Correlating corridor traffic loads with Vision Zero severe injury corridors, pavement condition, and nearby land use.

## Application Limitations & Inappropriate Uses

- AADT represents annualized daily averages at TxDOT count stations, not hourly peak congestion or local residential street volumes.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County (`CNTY_NM = 'Bexar'`) from TxDOT's statewide `TxDOT_AADT_Annuals_(Public_View)` FeatureServer and stored in WGS84 (`EPSG:4326`).

## Official References & Provenance

- **Authoritative source page:** [https://gis-txdot.opendata.arcgis.com/datasets/d5f56ecd2b274b4d8dc3c2d6fe67d37_0](https://gis-txdot.opendata.arcgis.com/datasets/d5f56ecd2b274b4d8dc3c2d6fe67d37_0)
- **Producer:** [Texas Department of Transportation (TxDOT)](https://gis-txdot.opendata.arcgis.com/)
- **License / Terms:** `other` ([TxDOT Open Data Portal Terms](https://gis-txdot.opendata.arcgis.com/))
