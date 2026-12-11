# AGENTS.md — USACE National Inventory of Dams (Bexar County)

All 68 dams in Bexar County from the U.S. Army Corps of Engineers (USACE) National Inventory of Dams (NID), including 41 High Hazard Potential dams (such as Olmos Dam, Calaveras Dam, and Braunig Lake Dam) and 27 USDA-NRCS watershed flood-control structures across Salado, Martinez, and Calaveras creeks.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/collection.json`
- **Upstream source:** `https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/NID_v1/FeatureServer/0`
- **Key attribute columns:** `NIDID`, `NAME`, `RIVER_OR_STREAM`, `HAZARD_POTENTIAL`, `PRIMARY_PURPOSE`, `NID_HEIGHT`, `NID_STORAGE`, `YEAR_COMPLETED`, `is_nrcs_watershed_dam`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Filtered strictly via `COUNTYSTATE = 'Bexar, Texas'` (exact 68 dams); nearby Medina Dam sits in Medina County just west of Bexar.
- Epoch-millisecond ArcGIS date fields (`DATA_UPDATED`, `LAST_INSPECTION_DATE`, etc.) are normalized to UTC ISO-8601 strings; redundant `LATITUDE`/`LONGITUDE` columns are dropped in favor of `EPSG:4326` geometry.

## Runnable Query Recipes

```sql
-- Top 15 Bexar dams by maximum storage capacity
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT NIDID, NAME, RIVER_OR_STREAM, HAZARD_POTENTIAL, PRIMARY_PURPOSE, YEAR_COMPLETED, NID_HEIGHT, NID_STORAGE, is_nrcs_watershed_dam
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet')
ORDER BY NID_STORAGE DESC NULLS LAST
LIMIT 15;
```

```sql
-- Breakdown by Hazard Potential and NRCS watershed program
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT HAZARD_POTENTIAL, is_nrcs_watershed_dam, count(*) AS dams
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet')
GROUP BY 1, 2
ORDER BY dams DESC;
```

