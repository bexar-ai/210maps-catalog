# USDA NASS Cropland Data Layer 2024 (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usda-cropland-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, complete class codes, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Annual 30-meter crop-specific and land-cover classification raster covering Bexar County, Texas (FIPS `48029`) for the 2024 growing season. Produced by the USDA National Agricultural Statistics Service (NASS) using Landsat, Sentinel-2, and Resourcesat-2 imagery trained on FSA Common Land Unit agricultural ground truth and NLCD non-agricultural land cover.

This mirror converts the Bexar County CropScape GeoTIFF into a lossless Cloud-Optimized GeoTIFF (`DEFLATE`, `PREDICTOR=2`, `512x512` tiles, `NEAREST` internal overviews) with explicit `nodata = 0` outside the county boundary, embedded band statistics, and the preserved USDA CDL color table.

## Quick Start

Inspect metadata directly over HTTP range requests without downloading the full file:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif
```

Read a windowed subset or compute land-cover shares in Python with `rasterio`:

```python
import numpy as np
import rasterio

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif"
with rasterio.open(url) as src:
    arr = src.read(1)
    vals, counts = np.unique(arr[arr != src.nodata], return_counts=True)
    for v, c in sorted(zip(vals, counts), key=lambda x: -x[1])[:10]:
        print(f"CDL {v:3d}: {c * 900 / 4046.856:,.1f} acres")
```

## Dominant Land Cover & Crop Classes (2024)

All 31 observed classes and RGB color hints are encoded in `collection.json` (`classification:classes`). Top classes across Bexar County:

| Value | Class | Area (Acres) | Share | Palette Hex |
| --- | --- | ---: | ---: | --- |
| `152` | Shrubland | 248,377.9 | 30.90% | `#C5D59E` |
| `123` | Developed/Medium Intensity | 116,198.5 | 14.45% | `#9A9A9A` |
| `122` | Developed/Low Intensity | 104,499.2 | 13.00% | `#9A9A9A` |
| `142` | Evergreen Forest | 94,323.1 | 11.73% | `#92CC92` |
| `121` | Developed/Open Space | 81,575.9 | 10.15% | `#9A9A9A` |
| `176` | Grass/Pasture | 68,280.3 | 8.49% | `#E8FFBE` |
| `124` | Developed/High Intensity | 42,098.0 | 5.24% | `#9A9A9A` |
| `190` | Woody Wetlands | 13,065.9 | 1.63% | `#7DB0B0` |
| `131` | Barren | 7,388.2 | 0.92% | `#CCBEA2` |
| `111` | Open Water | 7,150.0 | 0.89% | `#4A6FA2` |
| `141` | Deciduous Forest | 6,206.8 | 0.77% | `#92CC92` |
| `1` | Corn | 5,954.2 | 0.74% | `#FFD200` |
| `4` | Sorghum | 3,829.4 | 0.48% | `#FF9E0A` |
| `23` | Spring Wheat | 1,252.1 | 0.16% | `#D7B56B` |
| `24` | Winter Wheat | 989.4 | 0.12% | `#A46F00` |
| `28` | Oats | 766.6 | 0.10% | `#9F5888` |
| `2` | Cotton | 721.9 | 0.09% | `#FF2525` |
| `61` | Fallow/Idle Cropland | 648.9 | 0.08% | `#BEBE77` |

## Technical Specification

- **Format:** Cloud-Optimized GeoTIFF (`image/tiff; application=geotiff; profile=cloud-optimized`)
- **Dimensions:** `2247 × 2400` pixels (`30 m × 30 m`)
- **CRS:** `EPSG:5070` (NAD83 / Conus Albers, meters)
- **Data type:** `uint8` (1 band, `nodata = 0`, embedded palette)
- **Compression & tiling:** `DEFLATE` (`PREDICTOR=2`), `512×512` tiles, internal `NEAREST` overviews `[2, 4, 8]`

## Suggested Uses

- Mapping urban impervious intensity versus rural shrubland, pasture, and active farmland (corn, sorghum, winter wheat, cotton, pecans) in Bexar County.
- Quantifying riparian woody wetlands and agricultural land use across Edwards Aquifer recharge and contributing zones.
- Overlaying 30m land cover with FEMA floodplains, SSURGO soils, and parcel boundaries.

## Application Limitations & Inappropriate Uses

- Intended for county- and watershed-scale agricultural and land-cover analysis at 30m resolution; do not use individual pixels for parcel-level legal land-use determinations or tax appraisal valuation.
- Non-agricultural classes (Developed/Open Space through High Intensity, Forests, Shrubland, Wetlands) are inherited from NLCD and do not substitute for local municipal zoning (`cosa-zoning`).

## Known Biases, Caveats & Data Preparation

- Stored in native `EPSG:5070` (NAD83 / Conus Albers, meters) to preserve exact 30m pixel alignment with zero resampling artifacts.
- Pixel value `0` (rectangular collar outside Bexar County) is flagged as `nodata` so web maps and GIS tools render outside-county pixels transparently.
- Always use `NEAREST` resampling when warping or downsampling categorical class codes; bilinear or cubic resampling creates invalid intermediate class values.

## Official References & Provenance

- **Authoritative source:** [USDA NASS Cropland Data Layer](https://www.nass.usda.gov/Research_and_Science/Cropland/SARS1a.php) via [CropScape Web Service](https://nassgeodata.gmu.edu/axis2/services/CDLService/GetCDLFile?year=2024&fips=48029)
- **Producer:** USDA National Agricultural Statistics Service (NASS)
- **License:** `CC0-1.0` (U.S. Federal Public Domain, 17 U.S.C. § 105)
