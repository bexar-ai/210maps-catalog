# AGENTS.md — CDC PLACES Chronic Disease & Health Indicators by Tract (Bexar County, 2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/collection.json`
- **Upstream source:** `https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Pivoted 12,243 rows from `data.cdc.gov/resource/cwsq-ngmh.json` (`countyfips='48029'`, 371 populated tracts × 33 crude-prevalence measures) onto 375 US Census TIGERweb Bexar County tracts (`STATE='48' AND COUNTY='029'`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "GEOID", "NAME", "TRACT", "AREALAND", "AREAWATER", "total_population"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "GEOID", "NAME", "TRACT", "AREALAND", "AREAWATER", "total_population"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
