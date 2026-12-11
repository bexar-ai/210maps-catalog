# AGENTS.md — FEMA National Flood Hazard Layer (Bexar County)

Regulatory FEMA National Flood Hazard Layer (NFHL) flood hazard zone polygons for Bexar County (`DFIRM_ID='48029C'`), including 100-year Special Flood Hazard Areas (Zones AE, A, AO, AH), regulatory floodways, 500-year moderate-risk zones (0.2% annual chance), future-conditions floodplains, and Zone X minimal-hazard areas.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/collection.json`
- **Upstream source:** `https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28`
- **Key attribute columns:** `DFIRM_ID`, `VERSION_ID`, `FLD_AR_ID`, `STUDY_TYP`, `FLD_ZONE`, `ZONE_SUBTY`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84) with `AreaAcres` pre-computed in `EPSG:2278` (NAD83 / Texas South Central, US survey feet).
- Upstream FEMA sentinel values (`-9999`) in `STATIC_BFE`, `DEPTH`, `VELOCITY`, `BFE_REVERT`, and `DEP_REVERT` were normalized to `NULL` (note 17 rows retain upstream `+9999` in `VELOCITY`/`DEP_REVERT` where FEMA did not negate the sentinel).
- `FLD_ZONE='X'` covers both minimal-hazard areas AND moderate-risk 500-year / future-conditions polygons; always filter on `ZONE_SUBTY` or `SFHA_TF='T'` when isolating flood-risk areas.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "DFIRM_ID", "VERSION_ID", "FLD_AR_ID", "STUDY_TYP", "FLD_ZONE", "ZONE_SUBTY"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Breakdown of Bexar County flood hazard polygons and total acreage by zone & subtype
SELECT FLD_ZONE, ZONE_SUBTY, SFHA_TF, count(*) AS polygons, ROUND(SUM(AreaAcres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet')
GROUP BY 1, 2, 3
ORDER BY total_acres DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
