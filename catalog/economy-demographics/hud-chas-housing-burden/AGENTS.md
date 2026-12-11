# AGENTS.md — HUD CHAS Housing Cost Burden by Census Tract (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/collection.json`
- **Upstream source:** `https://www.huduser.gov/portal/datasets/cp.html`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Sourced from HUD `ACS_5YR_ESTIMATES_CHAS_TRACT/FeatureServer/1` (`GEOID LIKE '48029%'`) and curated to the 50 headline cost-burden, HAMFI, housing-problem, and affordability columns with full human-readable documentation.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "GEOID", "NAME", "STATE", "COUNTY", "CNTY_FIPS", "total_households"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "GEOID", "NAME", "STATE", "COUNTY", "CNTY_FIPS", "total_households"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
