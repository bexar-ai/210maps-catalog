# AGENTS.md — EPA EJScreen v2.32 Environmental Justice & National Walkability Index (Bexar County Block Groups)

All 1,139 Bexar County 2020 Census block groups (`FIPS 48029`) from U.S. EPA EJScreen v2.32 (2024 federal archive via PEDP mirror), enriched with EPA Smart Location Database National Walkability Index scores (1,139 matched block groups), combining 13 pollution/proximity indicators, U.S. percentiles, EJ exceedance counts, and neighborhood walkability.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/epa-bexar-ejscreen-walkability.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/collection.json`
- **Upstream source:** `https://services2.arcgis.com/w4yiQqB14ZaAGzJq/arcgis/rest/services/EJScreen_US_Percentiles_Block_Group_gdb_V_2.32_(Parent)_view/FeatureServer/0`
- **Key attribute columns:** `ID`, `ACSTOTPOP`, `P_DEMOGIDX_2`, `P_PM25`, `P_OZONE`, `P_PTRAF`, `EXCEED_COUNT_80`, `nat_walk_ind`, `walkability_tier`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Filtered strictly to Bexar County FIPS `48029` (1,139 block groups); redundant ArcGIS display-bin (`B_*`) and tooltip-text (`T_*`) columns from EJScreen were omitted while preserving all raw indicators, U.S. percentiles (`P_*`), and EJ indexes (`P_D2_*`).
- Joined EPA Walkability Index to 1,139 of 1,139 block groups (by exact `GEOID20`/`GEOID10` match first, then centroid-in-polygon fallback).

## Runnable Query Recipes

```sql
-- Highest cumulative environmental burden block groups in Bexar County
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT ID, ACSTOTPOP, EXCEED_COUNT_80, EXCEED_COUNT_90, P_DEMOGIDX_2, P_PM25, P_PTRAF, P_LDPNT, nat_walk_ind
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/epa-bexar-ejscreen-walkability.parquet')
ORDER BY EXCEED_COUNT_90 DESC, P_DEMOGIDX_2 DESC
LIMIT 20;
```

```sql
-- Most walkable block groups in Bexar County
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT ID, ACSTOTPOP, nat_walk_ind, walkability_tier, pct_zero_car_hh, P_DEMOGIDX_2
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/epa-bexar-ejscreen-walkability.parquet')
WHERE nat_walk_ind IS NOT NULL
ORDER BY nat_walk_ind DESC
LIMIT 20;
```

