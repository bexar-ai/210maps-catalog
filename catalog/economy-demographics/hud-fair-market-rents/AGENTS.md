# AGENTS.md — HUD Small Area Fair Market Rents by ZIP (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/collection.json`
- **Upstream source:** `https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Sourced from HUD Open Data `SAFMR_Year/FeatureServer/2` filtered to `HUD_CODE='METRO41700M41700'` intersecting Bexar County (plus all `782xx` ZCTAs).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "GEOID", "ZIP", "ZCTA5", "Metro_Name", "HUD_CODE", "Year_Designated"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "GEOID", "ZIP", "ZCTA5", "Metro_Name", "HUD_CODE", "Year_Designated"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
