# AGENTS.md — Texas RRC Oil & Gas Wells, Orphan Wells & Injection Wells (Bexar County)

All 12,248 Railroad Commission of Texas (RRC) mapped oil and gas well surface locations in Bexar County (`API LIKE '029%'`), enriched with official RRC Orphan Well (`57` wells) and Injection/Disposal Well (`7` wells) flags across the Somerset, Gas Ridge, Cooksey, and southern Bexar fields.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/collection.json`
- **Upstream source:** `https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/1`
- **Key attribute columns:** `API`, `GIS_SYMBOL_DESCRIPTION`, `well_status_category`, `is_orphan`, `is_injection_disposal`, `GIS_LOCATION_SOURCE`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Contains 12,248 exact Bexar County wells (`API LIKE '029%'`) joined by `API` against RRC Layer 2 (57 orphan wells) and Layer 4 (7 injection/disposal wells).
- Redundant NAD27/NAD83 coordinate columns (`GIS_LAT27`, `GIS_LONG27`, `GIS_LAT83`, `GIS_LONG83`) were dropped because `geometry` stores WGS84 coordinates in `EPSG:4326`.

## Runnable Query Recipes

```sql
-- List Bexar County RRC Orphan Wells and Injection/Disposal Wells
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT API, GIS_WELL_NUMBER, GIS_SYMBOL_DESCRIPTION, is_orphan, is_injection_disposal, GIS_LOCATION_SOURCE
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet')
WHERE is_orphan OR is_injection_disposal
ORDER BY is_orphan DESC, API
LIMIT 30;
```

```sql
-- Well counts by normalized status category
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT well_status_category, count(*) AS wells
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-oil-gas-wells/rrc-bexar-oil-gas-wells.parquet')
GROUP BY 1
ORDER BY wells DESC;
```

