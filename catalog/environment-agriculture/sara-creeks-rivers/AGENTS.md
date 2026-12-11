# AGENTS.md — SARA Creeks & Rivers (San Antonio River Basin)

236 named creeks, rivers, and tributary hydrography reaches across the San Antonio River Basin published by the San Antonio River Authority (SARA), derived from the USGS National Hydrography Dataset (NHD) and enriched with computed reach lengths in miles.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/arcgis/rest/services/Creeks_and_Rivers/FeatureServer/0`
- **Key attribute columns:** `GNIS_Name`, `Shape__Length`, `LengthMiles`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84) covering the full SARA basin (`[-99.56, 28.43, -96.79, 29.96]`).
- `LengthMiles` was computed during ingestion in `EPSG:2278` (US survey feet divided by 5,280); `Shape__Length` is the upstream ArcGIS length in US survey feet.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "GNIS_Name", "Shape__Length", "LengthMiles"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Longest 15 named rivers and creeks in the San Antonio River Basin
SELECT GNIS_Name, LengthMiles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet')
ORDER BY LengthMiles DESC
LIMIT 15;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
