# AGENTS.md — Edwards Aquifer Monitoring Wells, Springs & Gauges

Regional network of 198 Edwards Aquifer Authority (EAA) environmental monitoring sites — combining 67 groundwater monitoring wells (including the iconic J-17 San Antonio Pool and J-27 Uvalde Pool index wells), 6 spring sites (including Comal Springs and San Marcos Springs index springs), 85 rain gauges, 26 weather stations, and 14 stream gauges with live EAA Data Portal links.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/collection.json`
- **Upstream source:** `https://www.edwardsaquifer.org/wp-content/uploads/2026/11/EAAEnvironmentalDataCollectionSites.zip`
- **Key attribute columns:** `SiteInfoId`, `Site_Id`, `SiteName`, `SiteType`, `SiteStatus`, `County`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Combines EAA's `EAAEnvironmentalDataCollectionSites` (196 sites, including `J17WL` and `J27WL`) with `IndexSprings` (2 major index springs: `Comal Springs` and `San Marcos Springs`) into one unified `EPSG:4326` layer with `IsIndexSite=true` marking the 4 official drought-index stations (`SourceLayer` tracks exact upstream origin).
- Internal shapefile staff editor username fields (`created_us`, `last_edite`) were dropped; truncated shapefile column names (`AquiferZon`, `LandElevat`) were expanded to `AquiferZone` and `LandElevationFt`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "SiteInfoId", "Site_Id", "SiteName", "SiteType", "SiteStatus", "County"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count active Edwards Aquifer monitoring stations by type in Bexar County
SELECT SiteType, count(*) AS active_stations
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet')
WHERE County = 'Bexar' AND SiteStatus = 'Active'
GROUP BY SiteType
ORDER BY active_stations DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
