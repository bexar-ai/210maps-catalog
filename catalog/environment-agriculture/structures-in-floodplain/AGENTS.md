# AGENTS.md — Structures in the Floodplain (Bexar County)

Point inventory of 9,508 residential, commercial, rural, and public structures mapped inside regulatory floodplains across San Antonio and Bexar County, published by the City of San Antonio GIS / Public Works Storm Water Division with property use class, council district, ZIP code, and jurisdiction.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/collection.json`
- **Upstream source:** `https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Structures_In_Floodplain/FeatureServer/5`
- **Key attribute columns:** `PropID`, `Situs`, `State_cd`, `State_cd_Description`, `Parcel_Use_Type`, `Jurisdiction`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84). To protect residential privacy, the upstream BCAD `Owner` column (individual homeowner names) was stripped during ingestion while preserving public `PropID`, `Situs` address, property state class, use type, jurisdiction, council district, and ZIP code.
- 735 records carry `Notes='new'` indicating structures newly added in recent floodplain updates; 7.73% of rows have null `PropID`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "PropID", "Situs", "State_cd", "State_cd_Description", "Parcel_Use_Type", "Jurisdiction"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Floodplain structure exposure by San Antonio City Council District and Category
SELECT Council_District, Category, count(*) AS structures
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet')
GROUP BY 1, 2
ORDER BY Council_District, structures DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
