# TPWD Ecological Regions of Texas (Gould) — Bexar County

**[Open in data browser](https://210maps.com/#/environment-agriculture/tpwd-ecoregions/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions and tested DuckDB queries.

## Overview

Bexar County straddles the Balcones Escarpment, creating one of the sharpest ecological transitions in Texas. This dataset mirrors the Texas Parks and Wildlife Department (TPWD) Gould Ecoregions (`GouldRegions.shp`), clipped to Bexar County and enriched with Bexar-specific area shares:

| Region # | Ecoregion | Bexar Area (sq mi) | Share of Bexar County |
| --- | --- | ---: | ---: |
| `4` | Blackland Prairie | 664.73 | 52.94% |
| `7` | Edwards Plateau | 306.74 | 24.43% |
| `6` | South Texas Plains | 189.42 | 15.09% |
| `3` | Post Oak Savannah | 94.70 | 7.54% |

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/tpwd-ecoregions.parquet')) = 0 -->

## Quick Start

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT region_num, ecoregion, bexar_sq_mi, bexar_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/tpwd-ecoregions.parquet')
ORDER BY bexar_sq_mi DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `region_num` | `string` | TPWD Gould Ecoregion numeric code (3 = Post Oak Savannah, 4 = Blackland Prairie, 6 = South Texas Plains, 7 = Edwards Plateau). |
| `ecoregion` | `string` | Canonical ecoregion name (correcting the upstream spelling `Post Oak Savanah` to `Post Oak Savannah`). |
| `raw_name` | `string` | Original upstream TPWD `Name` attribute verbatim from `GouldRegions.shp`. |
| `name_caps` | `string` | Original upstream uppercase TPWD `NameCAPS` attribute. |
| `bexar_sq_mi` | `double` | Clipped area of this ecoregion inside Bexar County in square miles (computed in `EPSG:2278`). |
| `bexar_acres` | `double` | Clipped area of this ecoregion inside Bexar County in acres (computed in `EPSG:2278`). |
| `bexar_pct` | `double` | Percentage of Bexar County's total area covered by this ecoregion. |
| `texas_sq_mi` | `double` | Total statewide Texas area of the full unclipped ecoregion in square miles (`SqMiCalc` from TPWD). |
| `texas_acres` | `double` | Total statewide Texas area of the full unclipped ecoregion in acres (`AcresCalc` from TPWD). |
| `geometry` | `string` | Feature geometry (Polygon/MultiPolygon) in WGS 84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling row-group pruning. |

## Suggested Uses

- Classifying San Antonio neighborhoods, parks, and parcels by Texas vegetational region (Edwards Plateau karst uplands vs. Blackland Prairie clays vs. South Texas Brush Country).
- Contextualizing soil shrink-swell risk, native landscaping recommendations, wildfire fuel types, and Edwards Aquifer recharge hydrology.

## Application Limitations & Inappropriate Uses

- Gould Ecoregions represent broad regional vegetational boundaries (1:250,000+ thematic scale); ecological transitions along the Balcones Escarpment occur over gradual ecotones rather than razor-sharp parcel lines.
- For fine-scale land cover or vegetation mapping, pair with USDA Cropland Data Layer (`usda-cropland-2024`) or TPWD Ecological Mapping Systems (EMS) 10m rasters.

## Known Biases, Caveats & Data Preparation

- Clipped from statewide TPWD `GouldRegions.shp` (`EPSG:4269`) to Bexar County boundary and reprojected to `EPSG:4326`.
- Added canonical `ecoregion` column fixing TPWD's original typo `Post Oak Savanah` -> `Post Oak Savannah` while keeping `raw_name` verbatim.
- `texas_sq_mi` and `texas_acres` represent statewide totals from TPWD; use `bexar_sq_mi` and `bexar_acres` for Bexar County areas.

## Official References & Provenance

- **Authoritative source:** [TPWD Gould Ecoregions Base Layer](https://tpwd.texas.gov/gis/data/baselayers/gouldecoregions-zip/view)
- **Direct archive:** `https://tpwd.texas.gov/gis/data/baselayers/gouldecoregions-zip/at_download/file`
- **Producer:** Texas Parks & Wildlife Department (TPWD)
- **License:** `other` ([TPWD GIS Data Portal](https://tpwd.texas.gov/gis/data/))
