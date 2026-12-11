# AGENTS.md — Texas RRC Regulated Oil & Gas Pipelines (Bexar County)

354 Railroad Commission of Texas (RRC) regulated transmission and gathering pipeline segments intersecting Bexar County (665.1 total mapped miles), carrying natural gas, refined liquid products, crude oil, and HVLs with operator names, T-4 permits, diameters, and interstate status.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/rrc-bexar-pipelines.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/collection.json`
- **Upstream source:** `https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/12`
- **Key attribute columns:** `OPERATOR`, `COMMODITY_DESCRIPTION`, `SYSTEM_NAME`, `DIAMETER`, `T4PERMIT`, `STATUS`, `segment_miles`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Spatially filtered to pipeline segments intersecting the official Bexar County boundary (capturing both `COUNTY_FIPS = '029'` and boundary-crossing interstate lines).
- Small local utility distribution mains (e.g., CPS Energy neighborhood gas distribution pipes) are generally excluded from RRC's T-4 transmission/gathering layer.

## Runnable Query Recipes

```sql
-- Top pipeline operators by mapped mileage in Bexar County
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT OPERATOR, COMMODITY_DESCRIPTION, count(*) AS segments, round(sum(segment_miles), 1) AS miles, max(DIAMETER) AS max_diam_in
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/rrc-bexar-pipelines.parquet')
GROUP BY 1, 2
ORDER BY miles DESC
LIMIT 20;
```

```sql
-- Breakdown by commodity and interstate status
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT COMMODITY_DESCRIPTION, INTERSTATE, count(*) AS segments, round(sum(segment_miles), 1) AS miles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/rrc-bexar-pipelines.parquet')
GROUP BY 1, 2
ORDER BY miles DESC;
```

