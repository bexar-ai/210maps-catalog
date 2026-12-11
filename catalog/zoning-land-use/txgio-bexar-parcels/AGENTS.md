# AGENTS.md — TxGIO StratMap 2026 Land Parcels — Bexar County (BCAD)

Countywide 2026 BCAD property parcel boundaries (721,499 parcels) in Hilbert-sorted GeoParquet 1.1 (`ROW_GROUP_SIZE=8192`).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/collection.json`
- **Upstream source:** `https://data.geographic.texas.gov/collection/?c=1d33dafb-6e9c-40ac-887d-f4577909ed9b`
- **Key columns:** `PROP_ID`, `GEO_ID`, `SITUS_ADDR`, `situs_zip`, `STAT_LAND_USE`, `land_use_group`, `MKT_VALUE`, `GIS_AREA`, `LEGAL_DESC`

## Performance Tip: Always Filter on `bbox` First!

This file has 721,499 polygons stored in Hilbert-ordered row groups of 8,192 rows (~89 row groups). Including explicit `bbox` predicates (`bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat`) allows DuckDB and DuckDB-WASM to prune ~99% of row groups and fetch <2 MB over HTTP!

## Privacy & Omitted Fields

- **PII omitted:** `OWNER_NAME`, `NAME_CARE`, `MAIL_ADDR`, `MAIL_LINE1`, `MAIL_LINE2`, `MAIL_CITY`, `MAIL_STAT`, `MAIL_ZIP` were excluded to protect homeowner privacy and Texas Tax Code § 25.025 confidential owners.
- **Empty/zero upstream placeholders omitted:** `LAND_VALUE`, `IMP_VALUE`, `LEGAL_AREA`, `LGL_AREA_UNIT`, `LOC_LAND_USE`, `YEAR_BUILT`, and broken-out `SITUS_*` subfields (100% null/zero in upstream BCAD export). Use `MKT_VALUE` (numeric USD) and `SITUS_ADDR` / `situs_zip`.

## Attested Code Tables

### Texas Comptroller `STAT_LAND_USE` Codes (Top Bexar Codes)

| Code | Meaning | `land_use_group` |
| --- | --- | --- |
| `A1` | Real, Residential, Single-Family | `Single-Family Residential` |
| `A2` | Real, Residential, Mobile Homes | `Single-Family Residential` |
| `B1` | Real, Residential, Multifamily (Apartments) | `Multifamily Residential` |
| `B2` | Real, Residential, Two-Family (Duplex) | `Multifamily Residential` |
| `B6` | Real, Residential, Multifamily / Condo | `Multifamily Residential` |
| `C1` | Real, Vacant Platted Lots / Tracts | `Vacant Land` |
| `D1` | Real, Qualified Open-Space Land (Ag/Timber) | `Agricultural / Open Space` |
| `D2` | Real, Farm & Ranch Improvements on Qualified Open-Space Land | `Rural / Farm & Ranch` |
| `E1` | Real, Rural Land (Non-Qualified Open Space / Improvements) | `Rural / Farm & Ranch` |
| `E2` | Real, Rural Mobile Home / Farm & Ranch | `Rural / Farm & Ranch` |
| `F1` | Real, Commercial | `Commercial` |
| `F2` | Real, Industrial and Manufacturing | `Industrial` |
| `F3` | Real, Commercial / Exempt | `Commercial` |
| `J4`–`J7` | Utilities (Telephone, Railroad, Cable) | `Utility / Infrastructure` |
| `O1`, `O2` | Real, Residential Inventory (Unimproved / Improved) | `Residential Inventory` |
| `X` | Totally Exempt Property | `Exempt / Civic` |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- 1. Fast single-point parcel lookup using bbox pruning
SELECT PROP_ID, GEO_ID, SITUS_ADDR, STAT_LAND_USE, land_use_group, MKT_VALUE, GIS_AREA
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet')
WHERE bbox.xmin <= -98.4861 AND bbox.xmax >= -98.4861
  AND bbox.ymin <= 29.4260 AND bbox.ymax >= 29.4260
  AND ST_Contains(geometry, ST_Point(-98.4861, 29.4260));

-- 2. Parcel counts & median market value by land use group
SELECT land_use_group,
       count(*) AS parcels,
       round(median(MKT_VALUE)) AS median_mkt_value_usd,
       round(sum(GIS_AREA), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet')
WHERE MKT_VALUE > 0
GROUP BY land_use_group
ORDER BY parcels DESC;

-- 3. Median single-family appraised value by ZIP code (top 15 highest)
SELECT situs_zip, count(*) AS sf_parcels, round(median(MKT_VALUE)) AS median_value_usd
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet')
WHERE STAT_LAND_USE = 'A1' AND MKT_VALUE > 0 AND situs_zip IS NOT NULL
GROUP BY situs_zip
HAVING count(*) >= 500
ORDER BY median_value_usd DESC
LIMIT 15;
```
