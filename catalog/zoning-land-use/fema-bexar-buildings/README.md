# Bexar County Building Footprints (FEMA USA Structures)

**[Open in data browser](https://210maps.com/#/zoning-land-use/fema-bexar-buildings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for occupancy classifications, height units, Census Tract joins, and tested DuckDB recipes.

## Overview

Complete countywide building footprints for Bexar County (**705,709 structures**) extracted from the **FEMA / Oak Ridge National Laboratory (ORNL) USA Structures** Texas deliverable (`Deliverable20250606TX.zip`, June 2025, `FIPS = '48029'`). Unlike partial regional LiDAR footprint releases that do not yet cover Bexar County, USA Structures covers 100% of Bexar County across San Antonio, suburban municipalities, and unincorporated rural areas, with HAZUS occupancy classes (`OCC_CLS` / `PRIM_OCC`), building heights (`HEIGHT`), footprint square footage (`SQFEET`), and 2020 Census Tract codes (`CENSUSCODE`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet')) = 0 -->

## Quick Start

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT OCC_CLS,
       count(*) AS buildings,
       round(median(SQFEET)) AS median_sqft,
       round(median(HEIGHT), 1) AS median_height_m
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/fema-bexar-buildings/fema-bexar-buildings.parquet')
GROUP BY OCC_CLS
ORDER BY buildings DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `BUILD_ID` | `integer` | Unique FEMA / Oak Ridge National Laboratory (ORNL) USA Structures numeric identifier. |
| `OCC_CLS` | `string` | Broad HAZUS / FEMA occupancy class (`Residential`, `Commercial`, `Agriculture`, `Government`, `Education`, `Industrial`, `Utility and Misc`, `Assembly`, `Unclassified`). |
| `PRIM_OCC` | `string` | Detailed primary occupancy type (28 attested classes, e.g., `Single Family Dwelling`, `Retail Trade`, `Multi - Family Dwelling`, `Pre-K - 12 Schools`, `Emergency Response`). |
| `PROP_ADDR` | `string` | Associated street address of the structure (682,389 populated). |
| `PROP_CITY` | `string` | Associated municipality or postal city name. |
| `PROP_ZIP` | `string` | Associated 5-digit ZIP code. |
| `HEIGHT` | `double` | Estimated structure roof height above ground in **meters** derived from LiDAR / stereo elevation (populated on ~71% of structures; multiply by `3.28084` for feet). |
| `SQFEET` | `double` | Building footprint area in square feet. |
| `SQMETERS` | `double` | Building footprint area in square meters. |
| `CENSUSCODE` | `string` | 11-digit 2020 U.S. Census Tract FIPS GEOID containing the structure (joins directly to `usda-food-access` and `census-tracts-equity-variables`). |
| `FIPS` | `string` | 5-digit county FIPS code (`48029` = Bexar County, TX). |
| `POP_MEDIAN` | `integer` | ORNL LandScan-derived median estimated daytime/residential building population count. |
| `SOURCE` | `string` | Originating digitization / extraction source (e.g., ORNL, USGS, county GIS). |
| `VAL_METHOD` | `string` | FEMA/ORNL quality validation method. |
| `PROD_DATE` | `string` | FEMA/ORNL production date (`YYYY-MM-DD`). |
| `IMAGE_DATE` | `string` | Reference aerial/satellite imagery acquisition date (`YYYY-MM-DD`). |
| `geometry` | `string` | Building roofprint polygon geometry (Polygon/MultiPolygon) in WGS 84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling <2 MB DuckDB-WASM spatial pruning. |

## Suggested Uses

- Flood exposure assessment by spatially joining building footprints with FEMA NFHL 100-year/500-year floodplains (`environment-agriculture/fema-floodplains`).
- Urban heat island, impervious cover, solar rooftop potential, and urban morphology analysis by census tract (`CENSUSCODE`) or ZIP (`PROP_ZIP`).
- Combining footprints (`SQFEET`, `HEIGHT`) with BCAD parcels (`zoning-land-use/txgio-bexar-parcels`) and CoSA zoning (`zoning-land-use/cosa-zoning`).

## Application Limitations & Inappropriate Uses

- USA Structures maps structures greater than approximately 450 square feet; small sheds, garages, carports, or newly constructed buildings post-dating the source imagery (`IMAGE_DATE`) may not appear.
- `HEIGHT` is populated on ~70.7% of Bexar structures (499,267 buildings) and represents modeled roof height in **meters** above ground, not architectural story count or finished-floor elevation.

## Known Biases, Caveats & Data Preparation

- Filtered statewide `TX_Structures.gdb` (12.3M Texas buildings) to `FIPS = '48029'` (705,709 Bexar structures), validated geometries with `ST_MakeValid`, dropped 100%-empty placeholder columns (`SEC_OCC`, `OUTBLDG`, `H_ADJ_ELEV`, `L_ADJ_ELEV`) and redundant coordinate duplicates (`LONGITUDE`, `LATITUDE`), Hilbert-sorted, and wrote GeoParquet 1.1 with `bbox` covering (`ZSTD` level 11, `ROW_GROUP_SIZE=8192`).
- Note on TxGIO 2026 Building Footprints: as of the 2026-07-21 TxGIO StratMap release, Bexar County had 0 features in `stratmap26-building-footprints_48_blg.zip` (covering latitudes >= 29.67° N only), so FEMA/ORNL USA Structures is published here as the authoritative countywide public-domain source.

## Official References & Provenance

- **Authoritative source:** [FEMA Geospatial Resource Center — USA Structures](https://gis-fema.hub.arcgis.com/pages/usa-structures)
- **Direct archive:** `https://fema-femadata.s3.amazonaws.com/Partners/ORNL/USA_Structures/Texas/Deliverable20250606TX.zip`
- **Producer:** FEMA / Oak Ridge National Laboratory (ORNL)
- **License:** `CC0-1.0` (U.S. Federal Public Domain, 17 U.S.C. § 105)
