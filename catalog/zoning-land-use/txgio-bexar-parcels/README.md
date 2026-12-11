# TxGIO StratMap 2026 Land Parcels — Bexar County (BCAD)

**[Open in data browser](https://210maps.com/#/zoning-land-use/txgio-bexar-parcels/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for Texas Comptroller land-use code tables, PII redaction notes, and tested DuckDB single-parcel spatial lookup recipes.

## Overview

Countywide 2026 property parcel polygons for Bexar County (721,499 parcels) sourced from the Texas Geographic Information Office (TxGIO) StratMap Land Parcels program and Bexar Appraisal District (BCAD). The Parquet asset is Hilbert-sorted with `ROW_GROUP_SIZE=8192` and GeoParquet 1.1 `bbox` covering so single-address DuckDB / DuckDB-WASM lookups prune directly to a single ~1–2 MB row group over HTTP Range requests.

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet')) = 0 -->

## Quick Start

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Single-coordinate parcel lookup (prunes to 1 row group via bbox covering!)
SELECT PROP_ID, GEO_ID, SITUS_ADDR, STAT_LAND_USE, land_use_group, MKT_VALUE, GIS_AREA
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet')
WHERE bbox.xmin <= -98.4861 AND bbox.xmax >= -98.4861
  AND bbox.ymin <= 29.4260 AND bbox.ymax >= 29.4260
  AND ST_Contains(geometry, ST_Point(-98.4861, 29.4260));
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `PROP_ID` | `string` | Bexar Appraisal District (BCAD) property account identifier. |
| `GEO_ID` | `string` | BCAD geographic parcel account code (block/lot/parcel key, e.g., `05489-000-0010`). |
| `SITUS_ADDR` | `string` | Property street situs address (city/state/ZIP concatenated as published by BCAD). |
| `situs_zip` | `string` | 5-digit Texas ZIP code extracted from `SITUS_ADDR` (where present). |
| `STAT_LAND_USE` | `string` | Texas Comptroller Property Tax Assistance Division state land-use category code (`A1` single-family, `C1` vacant, `F1` commercial, etc.; decoded in AGENTS.md). |
| `land_use_group` | `string` | Plain-English property class derived from `STAT_LAND_USE` for mapping and aggregation. |
| `MKT_VALUE` | `double` | 2026 BCAD certified appraised market value in U.S. dollars (parsed to numeric `DOUBLE` from formatted currency string). |
| `GIS_AREA` | `double` | GIS-computed parcel area in acres. |
| `GIS_AREA_UNIT` | `string` | Area measurement unit for `GIS_AREA` (`Acres`). |
| `LEGAL_DESC` | `string` | BCAD abbreviated legal description (County Block / NCB, lot, plat, abstract). |
| `TAX_YEAR` | `integer` | Appraisal tax roll year (`2026`). |
| `DATE_ACQ` | `string` | TxGIO StratMap acquisition date (`2026-07-01`). |
| `SOURCE` | `string` | Originating appraisal district (`BEXAR APPRAISAL DISTRICT`). |
| `FIPS` | `integer` | 5-digit county FIPS code (`48029` = Bexar County, TX). |
| `COUNTY` | `string` | County name (`BEXAR`). |
| `geometry` | `string` | Parcel boundary geometry (Polygon/MultiPolygon) in WGS 84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling <2 MB DuckDB-WASM single-parcel row-group pruning. |

## Privacy & Omitted Columns

To protect residential homeowner privacy and prevent inadvertent publication of property owners exempt under **Texas Tax Code § 25.025** (judges, peace officers, public safety personnel, and victims of family violence), the following upstream ownership and mailing columns were **excluded** from this mirror:

- `OWNER_NAME`, `NAME_CARE`, `MAIL_ADDR`, `MAIL_LINE1`, `MAIL_LINE2`, `MAIL_CITY`, `MAIL_STAT`, `MAIL_ZIP`

Additionally, 13 upstream StratMap schema placeholder columns that were 100% null or constant zero in BCAD's 2026 export (`LAND_VALUE`, `IMP_VALUE`, `LEGAL_AREA`, `LGL_AREA_UNIT`, `LOC_LAND_USE`, `YEAR_BUILT`, `SITUS_NUM`, `SITUS_STRE`, `SITUS_ST_1`, `SITUS_ST_2`, `SITUS_CITY`, `SITUS_STAT`, `SITUS_ZIP`) were omitted to maximize compression and query speed. Authoritative ownership records remain available directly through [BCAD Property Search](https://bexar.trueautomation.com/) and the upstream TxGIO archive.

## Suggested Uses

- Parcel-level market value analysis, infill/vacant-land screening (`STAT_LAND_USE = 'C1'`), and neighborhood property composition across all of Bexar County (including unincorporated areas and suburban cities outside San Antonio city limits).
- Spatial joins with FEMA NFHL floodplains, CoSA zoning districts, building footprints, and VIA transit corridors.

## Application Limitations & Inappropriate Uses

- Parcel lines are compiled for ad valorem tax mapping and are **not legal boundary surveys**; consult recorded plats and a Texas Registered Professional Land Surveyor (RPLS) for legal property lines.
- BCAD's 2026 StratMap export provides total appraised market value (`MKT_VALUE`) without separate land vs. improvement breakdowns (`LAND_VALUE` and `IMP_VALUE` were zeroed upstream).

## Known Biases, Caveats & Data Preparation

- Upstream `MKT_VALUE` strings (e.g., `'$355,120.00'`) were parsed to numeric `DOUBLE` (USD) for direct numeric queries and choropleth styling.
- Added `situs_zip` (extracted from `SITUS_ADDR`) and `land_use_group` (plain-English grouping of Texas Comptroller `STAT_LAND_USE` codes).
- Geometries validated with `make_valid`, forced 2D in `EPSG:4326`, Hilbert-sorted, and written as GeoParquet 1.1 with `bbox` covering (`ZSTD` level 11, `ROW_GROUP_SIZE=8192`).

## Official References & Provenance

- **Authoritative source:** [TxGIO StratMap 2026 Land Parcels](https://data.geographic.texas.gov/collection/?c=1d33dafb-6e9c-40ac-887d-f4577909ed9b)
- **Direct archive:** `https://data.geographic.texas.gov/1d33dafb-6e9c-40ac-887d-f4577909ed9b/resources/stratmap26-landparcels_48029_lp.zip`
- **Producer:** Texas Geographic Information Office (TxGIO) / Bexar Appraisal District (BCAD)
- **License:** `CC0-1.0` (Public Domain)
