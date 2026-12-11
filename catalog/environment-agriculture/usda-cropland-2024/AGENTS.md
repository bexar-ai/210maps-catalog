# AGENTS.md — USDA NASS Cropland Data Layer 2024 (Bexar County)

30-meter 2024 crop-specific and land-cover classification COG for Bexar County, Texas (FIPS `48029`), mirrored from USDA NASS CropScape in native `EPSG:5070`.

## Direct Endpoints

- **COG asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/collection.json`
- **Upstream API:** `https://nassgeodata.gmu.edu/axis2/services/CDLService/GetCDLFile?year=2024&fips=48029`
- **Upstream stats API:** `https://nassgeodata.gmu.edu/axis2/services/CDLService/GetCDLStat?year=2024&fips=48029&format=json`

## CRS, Units & Grid Conventions

- **Native CRS:** `EPSG:5070` (NAD83 / Conus Albers, meters)
- **Pixel size:** `30.0 m × 30.0 m` (`900 m²` = `0.2223948 acres` per pixel)
- **Dimensions:** `2247 × 2400` (`1` band, `uint8`, `nodata = 0`)
- **Compression:** `DEFLATE` (`PREDICTOR=2`), `512×512` internal tiles, `NEAREST` overviews `[2, 4, 8]`
- **Resampling warning:** Categorical integer codes — ALWAYS use `Resampling.nearest` when reprojecting or clipping.

## Key Class Codes

- `1` Corn, `2` Cotton, `4` Sorghum, `23` Spring Wheat, `24` Winter Wheat, `28` Oats, `61` Fallow/Idle Cropland, `74` Pecans
- `111` Open Water, `121`–`124` Developed (Open Space -> High Intensity), `131` Barren
- `141`–`143` Forest (Deciduous / Evergreen / Mixed), `152` Shrubland, `176` Grass/Pasture, `190` Woody Wetlands, `195` Herbaceous Wetlands
- Full 31-class lookup table with RGB hex `color_hint` lives in `collection.json` (`assets.data["classification:classes"]`).

## Runnable Recipes

### Inspect COG over HTTP with GDAL

```bash
gdalinfo /vsicurl/https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif
```

### Sample land cover at a San Antonio coordinate with `rasterio`

```python
import rasterio
from pyproj import Transformer

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif"
lon, lat = -98.4936, 29.4241  # Downtown San Antonio
with rasterio.open(url) as src:
    x, y = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True).transform(lon, lat)
    val = int(next(src.sample([(x, y)]))[0])
    print("CDL class code:", val)
```

### Windowed read & zonal summary with `rioxarray`

```python
import rioxarray

url = "https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-cropland-2024/usda-cropland-2024.tif"
da = rioxarray.open_rasterio(url, masked=True).squeeze("band", drop=True)
print(da.rio.crs, da.shape, da.rio.resolution())
# Clip to a WGS84 bounding box (e.g., southern Bexar farmland)
sub = da.rio.clip_box(minx=-98.60, miny=29.18, maxx=-98.40, maxy=29.32, crs="EPSG:4326")
print("Valid pixels in clip:", int(sub.count()))
```
