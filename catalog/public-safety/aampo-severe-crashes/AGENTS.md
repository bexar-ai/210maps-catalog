# AGENTS.md — AAMPO Fatal & Serious Injury (KA) Crashes (2019–2024)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/collection.json`
- **Upstream source:** `https://openmap-nexus-aampo.hub.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from AAMPO's `KA_Crashes_in_AAMPO_Region_from_2019_to_2024` FeatureServer in `EPSG:4326`; epoch millisecond dates converted to ISO `YYYY-MM-DD` strings.
- Covers the full AAMPO multi-county planning region (Bexar, Comal, Guadalupe, Kendall, and portions of adjacent counties); filter `County = 'Bexar'` for county-only totals.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "Crash_ID", "Date", "Time", "Year", "Month"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
