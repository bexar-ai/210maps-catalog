# AGENTS.md — Flood-Related Fatalities in Bexar County (1993–Present)

Historical geocoded record of 53 flood-related fatalities across San Antonio and Bexar County from 1993 through 2025/2026 published by City of San Antonio GIS / Public Works Storm Water, detailing incident date, creek/roadway location, circumstance (`Vehicle/Towed Trailer`, `In Water`, `Outside/Open Areas`), jurisdiction, ZIP code, and event narrative.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/collection.json`
- **Upstream source:** `https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Flood_Related_Fatalities_Bexar_County/FeatureServer/0`
- **Key attribute columns:** `Location`, `Location_Type`, `Fatalities`, `Name`, `Age`, `Gender`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84). Upstream epoch-millisecond `Date` was converted to ISO `EventDate` (`YYYY-MM-DD`) plus integer `Year` for clean SQL filtering.
- Upstream column typo `Counicl_District` and value typo `Unincorpoarted` (in `Jurisdiction`, 3 rows) are preserved verbatim from the City of San Antonio source layer so schemas remain 1:1 traceable.
- Contains historical public-record deceased individual names and NWS event descriptions as published by the City of San Antonio; handle respectfully in public visualizations.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "Location", "Location_Type", "Fatalities", "Name", "Age", "Gender"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bexar County flood fatalities by circumstance and decade
SELECT (Year / 10) * 10 AS decade, Location_Type, count(*) AS fatalities
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet')
GROUP BY 1, 2
ORDER BY decade, fatalities DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/flood-fatalities-bexar/flood-fatalities-bexar.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
