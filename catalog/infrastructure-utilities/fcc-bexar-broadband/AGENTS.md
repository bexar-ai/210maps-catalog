# AGENTS.md — FCC Bexar County Broadband Availability (BDC Dec 2025, H3-8)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/collection.json`
- **Upstream source:** `https://broadbandmap.fcc.gov/home`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Sourced from the FCC / Esri PolicyMaps December 2025 BDC H3-8 FeatureServer (`FeatureServer/5`) clipped to the Bexar County WGS84 bounding box (`-98.81, 29.11, -98.11, 29.76`).
- Derived fields `served_pct`, `fiber_pct`, and `broadband_tier` are computed directly from `TotalBSLs`, `ServedBSLs`, `UnderservedBSLs`, `UnservedBSLs`, and `ServedBSLsFiber`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "GEOID", "TotalBSLs", "ServedBSLs", "UnderservedBSLs", "UnservedBSLs", "ServedBSLsFiber"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "GEOID", "TotalBSLs", "ServedBSLs", "UnderservedBSLs", "UnservedBSLs", "ServedBSLsFiber"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
