# AGENTS.md — TxGIO / USDA NAIP 2024 Aerial Imagery Mosaic (Bexar County)

Countywide 2024 true-color aerial imagery COG for Bexar County, Texas (`EPSG:3857`, 2.4m ground resolution, RGBA `WEBP` Q85) built from 101 USDA FSA / TxGIO 2024 NAIP 60cm tiles.

## Direct Endpoints

- **COG asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/collection.json`
- **Upstream TxGIO page:** `https://data.geographic.texas.gov/collection/?c=7e795b90-d89d-42a0-8bc9-4a7ef9b99e93`
- **Upstream STAC mirror:** `https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip`

## CRS, Units & Grid Conventions

- **CRS:** `EPSG:3857` (WGS 84 / Pseudo-Mercator, meters)
- **Pixel size:** `2.76 m × 2.76 m` in EPSG:3857 (`2.40 m` true ground resolution at 29.4°N)
- **Dimensions:** `27808 × 29923` (`4` bands: Red, Green, Blue, Alpha; `uint8`)
- **Compression:** `WEBP` (`QUALITY=85`), `512×512` internal tiles, `LANCZOS` internal overviews `[2, 4, 8, 16, 32, 64]`
- **Coverage mask:** Band 4 (`alpha`) is `255` inside Bexar County and `0` outside.

## Runnable Recipes

### Inspect COG over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif
```

### Extract a neighborhood RGB GeoTIFF over HTTP with `gdal_translate`

```bash
gdal_translate -projwin -10965000 3432000 -10961000 3428000 \
  -b 1 -b 2 -b 3 \
  /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif downtown_sa_naip_2024.tif
```

### Read a WGS84 bounding box chip with `rioxarray`

```python
import rioxarray

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-bexar-naip-2024/txgio-bexar-naip-2024.tif"
da = rioxarray.open_rasterio(url, overview_level=1)  # fast 4m overview; omit for full 2m
chip = da.rio.clip_box(minx=-98.50, miny=29.41, maxx=-98.47, maxy=29.44, crs="EPSG:4326")
print("Chip shape:", chip.shape, "CRS:", chip.rio.crs)
```
