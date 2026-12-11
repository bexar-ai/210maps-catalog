# AGENTS.md — Bexar County Watershed Boundaries (USGS WBD HUC12)

USGS Watershed Boundary Dataset (WBD) HUC12 subwatersheds clipped to Bexar County and enriched with parent HUC10 and HUC8 names.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/txgio-wbd-watersheds.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/collection.json`
- **Upstream source:** `https://data.geographic.texas.gov/collection/?c=a3246604-801d-438e-a200-f97976a83659`
- **Key columns:** `huc12`, `name`, `huc10`, `huc10_name`, `huc8`, `huc8_name`, `tohuc`, `bexar_acres`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326` (WGS 84 decimal degrees, 2D).
- **Area calculations:** Use precomputed `bexar_acres` / `bexar_sqkm` for Bexar-clipped area, or transform to `EPSG:2278` (US survey feet) / `EPSG:32614` (UTM 14N meters) before calling `ST_Area`.
- **Full vs. clipped area:** `areaacres` is the full unclipped USGS subwatershed area (extending into neighboring counties); `bexar_acres` is strictly inside Bexar County.

## Attested Code Tables

### `hutype` (Hydrologic Unit Type)

| Code | Meaning |
| --- | --- |
| `S` | Standard hydrologic unit (drains to a single outlet) |
| `M` | Multiple-outlet / closed-or-frontal standard unit |
| `C` | Closed basin (internal drainage) |
| `F` | Frontal unit |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- 1. Point-in-polygon subwatershed lookup (Downtown San Antonio / Alamo)
SELECT huc12, name AS subwatershed, huc10_name, huc8_name, tohuc, bexar_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/txgio-wbd-watersheds.parquet')
WHERE ST_Contains(geometry, ST_Point(-98.4861, 29.4260));

-- 2. Summarize Bexar County area by HUC8 river subbasin
SELECT huc8, huc8_name, count(*) AS huc12_count,
       round(sum(bexar_acres), 1) AS bexar_acres,
       round(sum(bexar_sqkm), 2) AS bexar_sqkm
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/txgio-wbd-watersheds/txgio-wbd-watersheds.parquet')
GROUP BY huc8, huc8_name
ORDER BY bexar_acres DESC;
```
