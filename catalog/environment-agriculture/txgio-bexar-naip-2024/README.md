# TxGIO / USDA NAIP 2024 Aerial Imagery Mosaic (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/txgio-bexar-naip-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS/resolution details, band layout, and runnable `rasterio`, `rioxarray`, and `gdalinfo /vsicurl/...` recipes.

## Overview

Countywide 2024 true-color aerial orthoimagery mosaic covering 100% of Bexar County, Texas. Built from **101 USDA Farm Service Agency (FSA) 2024 NAIP 60cm tiles** acquired between `2024-09-29` and `2024-11-06` (the same acquisition distributed as a 3.03 GB MrSID archive on TxGIO DataHub, sourced from native public-domain USDA NAIP GeoTIFF COGs).

Encoded for ultra-fast interactive browser and cloud streaming as a single **4-band RGBA `WEBP` (quality 85) Cloud-Optimized GeoTIFF** in Web Mercator (`EPSG:3857`) at **2.4-meter ground resolution** (`2.76 m` Mercator pixel spacing) with `512×512` internal tiles, a complete `LANCZOS` internal overview pyramid, and transparent alpha outside the Bexar County boundary.

## Quick Start

Inspect metadata directly over HTTP range requests:

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif
```

Stream a crisp neighborhood chip around Downtown San Antonio in Python with `rasterio`:

```python
import rasterio
from pyproj import Transformer
from rasterio.windows import from_bounds

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif"
tf = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
minx, miny = tf.transform(-98.505, 29.415)
maxx, maxy = tf.transform(-98.480, 29.435)

with rasterio.open(url) as src:
    win = from_bounds(minx, miny, maxx, maxy, src.transform)
    rgb = src.read([1, 2, 3], window=win)
    print("Chip shape (C, H, W):", rgb.shape)
```

## Technical Specification

- **Format:** Cloud-Optimized GeoTIFF (`image/tiff; application=geotiff; profile=cloud-optimized`)
- **Dimensions:** `27808 × 29923` pixels (`2.4 m` ground / `2.76 m` Web Mercator)
- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator — zero client reprojection in web maps)
- **Bands:** 4 (`Red`, `Green`, `Blue`, `Alpha`; `uint8`)
- **Compression & tiling:** `WEBP` (`QUALITY=85`), `512×512` internal tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **File size:** `218.1 MB` (compact HTTP range-streaming mosaic)

## Suggested Uses

- High-clarity 2024 visual basemap for inspecting urban development, tree canopy, rooftops, quarries, solar installations, and river corridors across Bexar County.
- Overlaying parcels, zoning, FEMA floodplains, and building footprints against recent 2024 aerial photography.
- Extracting lightweight neighborhood chips directly over HTTP Range requests for computer vision and civic reporting.

## Application Limitations & Inappropriate Uses

- Resampled from 60cm native USDA NAIP to 2.4m ground resolution with lossy RGB WEBP compression (Q85) and without the 4th Near-Infrared (NIR) band so the full county streams smoothly in a browser; for 60cm raw 4-band RGB+NIR radiometric NDVI analysis, fetch the individual source NAIP tiles via the upstream TxGIO/USDA links below.
- Not a legal cadastral survey; horizontal positional accuracy reflects USDA NAIP orthorectification standards (±4m at 95% confidence).

## Known Biases, Caveats & Data Preparation

- Built from 101 leaf-on 2024 USDA FSA NAIP tiles (`2024-09-29` – `2024-11-06`) clipped cleanly to the official Bexar County boundary with an embedded Alpha mask (band 4).
- Minor radiometric seam lines may appear between adjacent flight lines acquired on different dates in October–November 2024.

## Official References & Provenance

- **Authoritative source:** [TxGIO DataHub — 2024 Texas NAIP Imagery](https://data.geographic.texas.gov/collection/?c=7e795b90-d89d-42a0-8bc9-4a7ef9b99e93) and [USDA FSA NAIP](https://naip-usdaonline.hub.arcgis.com/)
- **Producer:** USDA Farm Service Agency (FSA) / Texas Geographic Information Office (TxGIO)
- **License:** `CC0-1.0` Universal (U.S. Federal Public Domain, 17 U.S.C. § 105)
