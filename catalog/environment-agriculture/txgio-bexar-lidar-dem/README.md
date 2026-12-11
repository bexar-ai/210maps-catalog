# TxGIO 2021 Bexar County LiDAR Bare-Earth DEM (5m)

**[Open in data browser](https://210maps.com/#/environment-agriculture/txgio-bexar-lidar-dem/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS/vertical datum conventions, elevation conversion formulas, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Countywide **5-meter bare-earth Digital Elevation Model (DEM)** covering 100% of Bexar County, Texas. Built by mosaicking all **98 TxGIO StratMap 2021 2-foot airborne LiDAR DEM quarter-quads** (acquired January 26 – March 7, 2021 by Sanborn Mapping Company with AECOM QA/QC), resampling via area-averaging to 5.0m in `EPSG:26914` (NAD83 / UTM Zone 14N), and converting elevations from US survey feet to **NAVD88 meters** (`Float32`).

The collection publishes two Cloud-Optimized GeoTIFFs:

- **`txgio-bexar-lidar-dem.tif`** (`roles: ["data"]`): Exact Float32 bare-earth ground elevation in NAVD88 meters (`DEFLATE`, `PREDICTOR=3`, `512×512` tiles, `AVERAGE` internal overviews, `nodata = -9999`).
- **`txgio-bexar-lidar-dem-hillshade.tif`** (`roles: ["visual"]`): Pre-rendered 8-bit RGBA multidirectional hillshade blended with hypsometric terrain coloring in `EPSG:3857` (`WEBP Q88`, `512×512` tiles, `LANCZOS` overviews) for instant interactive web rendering.

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif
```

Sample bare-earth elevation at any San Antonio location in Python with `rasterio`:

```python
import rasterio
from pyproj import Transformer

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif"
lon, lat = -98.4861, 29.4260  # The Alamo
with rasterio.open(url) as src:
    x, y = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True).transform(lon, lat)
    elev_m = float(next(src.sample([(x, y)]))[0])
    print(f"Elevation: {elev_m:.2f} m ({elev_m * 3.2808333:.1f} ft NAVD88)")
```

## Elevation Statistics (Bexar County)

| Metric | Value (NAVD88 m) | Value (US Survey ft) |
| --- | ---: | ---: |
| Minimum | `115.69 m` | `379.6 ft` |
| Maximum | `578.86 m` | `1899.1 ft` |
| Mean | `247.01 m` | `810.4 ft` |
| Std. Dev. | `81.99 m` | `269.0 ft` |
| Valid pixels inside county | `67.92%` | — |

## Technical Specification

- **Primary DEM (`data`):** `Float32`, `13380 × 14306` px (`5.0 m`), `EPSG:26914`, `DEFLATE (PREDICTOR=3)`, `512×512` tiles, `AVERAGE` overviews `[2, 4, 8, 16, 32]`, `nodata = -9999`, `375.1 MB`
- **Visual Hillshade (`visual`):** `uint8` RGBA, `13420 × 14413` px, `EPSG:3857`, `WEBP Q88`, `512×512` tiles, `LANCZOS` overviews `[2, 4, 8, 16, 32]`, `13.0 MB`

## Suggested Uses

- Delineating watersheds, drainage channels, low-water crossings, and overland flow paths along the San Antonio River, Leon Creek, Salado Creek, Medina River, and Olmos Basin.
- Computing terrain slope, aspect, topographic wetness index, and karst relief along the Balcones Escarpment / Edwards Aquifer Recharge Zone.
- Pairing with FEMA floodplains and TxGIO building footprints for flood-depth and urban morphology analysis.

## Application Limitations & Inappropriate Uses

- Resampled from 2-foot native LiDAR to a 5-meter countywide mosaic for fast cloud streaming; not a substitute for site-specific engineering surveys, FEMA Elevation Certificates (EC), or 2-foot hydraulic culvert design.
- Bare-earth classification removes buildings, trees, and bridge decks (bridges/overpasses are hydro-flattened or cut away per LiDAR ground classification).

## Known Biases, Caveats & Data Preparation

- Native TxGIO StratMap 2021 tiles are `2.0 ft` horizontal (`EPSG:6588`) and vertical US survey feet (NAVD88); this mosaic transforms horizontal coordinates to `EPSG:26914` (`5.0 m` pixels, area-averaged) and multiplies elevations by `0.30480060960121924` so horizontal and vertical units are both meters.
- Clipped cleanly to the official Bexar County boundary polygon with `nodata = -9999.0`.

## Official References & Provenance

- **Authoritative source:** [TxGIO DataHub — 2021 Bexar & Travis Counties StratMap LiDAR](https://data.geographic.texas.gov/collection/?c=447db89a-58ee-4a1b-a61f-b918af2fb0bb)
- **Producer:** Texas Geographic Information Office (TxGIO) / Strategic Mapping Program (StratMap)
- **License:** `CC0-1.0` Universal Public Domain
