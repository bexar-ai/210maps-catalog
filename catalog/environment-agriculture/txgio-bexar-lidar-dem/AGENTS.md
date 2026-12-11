# AGENTS.md — TxGIO 2021 Bexar County LiDAR Bare-Earth DEM (5m)

Countywide 5-meter bare-earth LiDAR DEM for Bexar County, Texas (`EPSG:26914`, `Float32`, NAVD88 meters) mosaicked from 98 TxGIO StratMap 2021 2-foot LiDAR DEM quarter-quads, plus an `EPSG:3857` shaded-relief visual COG.

## Direct Endpoints

- **Primary Float32 DEM COG:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif`
- **Visual Hillshade COG:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem-hillshade.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/collection.json`
- **Upstream source:** `https://data.geographic.texas.gov/collection/?c=447db89a-58ee-4a1b-a61f-b918af2fb0bb`

## CRS, Units & Grid Conventions

- **Primary DEM CRS:** `EPSG:26914` (NAD83 / UTM Zone 14N, meters)
- **Horizontal resolution:** `5.0 m × 5.0 m` (`13380 × 14306` px)
- **Vertical units:** **NAVD88 meters** (`Float32`, `nodata = -9999.0`). Multiply by `3.2808333333` for US survey feet.
- **Range:** `115.69 m` to `578.86 m` (mean `247.01 m`)
- **Compression:** `DEFLATE` (`PREDICTOR=3`), `512×512` tiles, `AVERAGE` internal overviews `[2, 4, 8, 16, 32]`
- **Visual COG:** `EPSG:3857` 4-band RGBA `WEBP Q88`, `512×512` tiles, `LANCZOS` overviews `[2, 4, 8, 16, 32]`

## Runnable Recipes

### Inspect COG over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif
```

### Extract a windowed elevation patch & compute slope with `rioxarray`

```python
import numpy as np
import rioxarray

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif"
da = rioxarray.open_rasterio(url, masked=True).squeeze("band", drop=True)
# Clip around Government Canyon / Balcones Escarpment
sub = da.rio.clip_box(minx=-98.79, miny=29.52, maxx=-98.68, maxy=29.62, crs="EPSG:4326")
dy, dx = np.gradient(sub.values, 5.0, 5.0)
slope_deg = np.degrees(np.arctan(np.hypot(dx, dy)))
print("Min/Max elev (m):", float(sub.min()), float(sub.max()), "Mean slope (deg):", float(np.nanmean(slope_deg)))
```

### Stream a clipped terrain window with `gdal_translate`

```bash
gdal_translate -projwin 545000 3260000 555000 3250000 \
  /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-lidar-dem/txgio-bexar-lidar-dem.tif downtown_sa_5m_dem.tif
```
