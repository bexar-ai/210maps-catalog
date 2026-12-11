# AGENTS.md — HUD Qualified Opportunity Zones (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/collection.json`
- **Upstream source:** `https://opportunityzones.hud.gov/`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Sourced from HUD `Opportunity_Zones/FeatureServer/13` (`STATE='48' AND COUNTY='029'`) and enriched 24/24 on `GEOID10` with HUD `Opportunity_Zones_2/FeatureServer/0` ACS metrics.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "GEOID10", "STATE", "COUNTY", "TRACT", "STUSAB", "STATE_NAME"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "GEOID10", "STATE", "COUNTY", "TRACT", "STUSAB", "STATE_NAME"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
