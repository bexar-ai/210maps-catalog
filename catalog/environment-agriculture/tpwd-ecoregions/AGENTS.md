# AGENTS.md — TPWD Ecological Regions of Texas (Gould) — Bexar County

TPWD Gould Ecoregions of Texas clipped to Bexar County (4 ecological regions meeting along the Balcones Escarpment).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/tpwd-ecoregions.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/collection.json`
- **Upstream source:** `https://tpwd.texas.gov/gis/data/baselayers/gouldecoregions-zip/view`
- **Key columns:** `region_num`, `ecoregion`, `bexar_sq_mi`, `bexar_acres`, `bexar_pct`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326` (WGS 84 decimal degrees).
- **Area distinction:** Use `bexar_sq_mi` / `bexar_acres` for Bexar County area; `texas_sq_mi` / `texas_acres` are statewide totals from TPWD.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- 1. Determine ecoregion for a given coordinate (e.g., Government Canyon / NW Bexar)
SELECT region_num, ecoregion, bexar_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/tpwd-ecoregions.parquet')
WHERE ST_Contains(geometry, ST_Point(-98.765, 29.555));

-- 2. Rank ecoregions by share of Bexar County
SELECT ecoregion, bexar_sq_mi, bexar_acres, bexar_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tpwd-ecoregions/tpwd-ecoregions.parquet')
ORDER BY bexar_sq_mi DESC;
```
