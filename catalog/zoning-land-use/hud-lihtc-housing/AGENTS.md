# AGENTS.md — HUD LIHTC Affordable Housing Properties (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/collection.json`
- **Upstream source:** `https://www.huduser.gov/portal/datasets/lihtc.html`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Filtered to Bexar County via HUD filter `STATE2KX='48' AND CURCNTY='29'` (note unpadded `CURCNTY`).
- Personal contact fields (`CONTACT`, `CO_TEL`, `CO_ADD*`) and internal USPS geocoding diagnostic codes were removed prior to publication; HUD sentinel years (`8888`/`9999`) were normalized to null.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "HUD_ID", "PROJECT", "PROJ_ADD", "PROJ_CTY", "PROJ_ST", "PROJ_ZIP"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "HUD_ID", "PROJECT", "PROJ_ADD", "PROJ_CTY", "PROJ_ST", "PROJ_ZIP"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
