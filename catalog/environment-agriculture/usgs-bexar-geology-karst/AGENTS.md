# AGENTS.md — USGS Geologic Atlas (1:250K), Balcones Fault Zone & Carbonate Karst (Bexar County)

Unified Bexar County bedrock geology, structural fault, and karst dataset combining 473 USGS/BEG Geologic Atlas of Texas (1:250,000) rock unit polygons enriched with full `tblRockUnit250K` formation names and lithologies, 141 Balcones Fault Zone lines, and 110 TPWD/USGS Carbonate Karst polygons.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/collection.json`
- **Upstream source:** `https://txgeo.usgs.gov/arcgis/rest/services/GDT/GeologicDatabaseOfTexas250K/MapServer`
- **Key attribute columns:** `feature_layer`, `map_category`, `unit_code`, `unit_name`, `geologic_period`, `karst_type`, `fault_type`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Joined `RockUnitPoly250K` with MapServer Table 12 (`tblRockUnit250K`) on `ROCKUNIT_ID` to surface full human-readable formation names and lithologies.
- Spatially filtered to features intersecting the official Bexar County boundary.

## Runnable Query Recipes

```sql
-- Top geologic formations in Bexar County by polygon count
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT unit_code, unit_name, geologic_period, count(*) AS polygons
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet')
WHERE feature_layer = 'geologic_unit'
GROUP BY 1, 2, 3
ORDER BY polygons DESC
LIMIT 15;
```

```sql
-- Summary of Carbonate Karst zones and Balcones Faults
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT feature_layer, coalesce(karst_type, fault_type, map_category) AS detail, count(*) AS features
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usgs-bexar-geology-karst/usgs-bexar-geology-karst.parquet')
WHERE feature_layer IN ('carbonate_karst', 'balcones_fault')
GROUP BY 1, 2
ORDER BY 1, features DESC;
```

