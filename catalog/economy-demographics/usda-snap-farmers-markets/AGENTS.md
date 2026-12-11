# AGENTS.md — USDA SNAP-Authorized Retailers & Farmers Markets (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/collection.json`
- **Upstream source:** `https://www.fns.usda.gov/snap/retailer-locator`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Combines USDA FNS `snap_retailer_location_data/FeatureServer/0` (`State='TX' AND County='BEXAR'`) and USDA Local Food `US_Farmers_Markets/FeatureServer/0` spatially filtered to Bexar County.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "record_id", "source_dataset", "name", "store_type", "address", "city"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "record_id", "source_dataset", "name", "store_type", "address", "city"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
