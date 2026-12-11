# AGENTS.md — USFWS National Wetlands Inventory (Bexar County)

Complete U.S. Fish and Wildlife Service (USFWS) National Wetlands Inventory (NWI) for Bexar County comprising 10,447 Cowardin-classified wetland and deepwater habitat polygons (17,648.1 total mapped acres), including riverine channels, freshwater ponds, emergent and forested/shrub wetlands, and reservoirs (Calaveras, Braunig, Mitchell, Woodlawn).

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/usfws-bexar-wetlands.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/collection.json`
- **Upstream source:** `https://fwspublicservices.wim.usgs.gov/wetlandsmapservice/rest/services/Wetlands/MapServer/0`
- **Key attribute columns:** `ATTRIBUTE`, `WETLAND_TYPE`, `cowardin_system`, `ACRES`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Fetched via parallel spatial tiling over Bexar County and deduplicated by `OBJECTID`, yielding 10,447 polygons intersecting the Bexar County boundary.
- Decoded `cowardin_system` from the leading letter of `ATTRIBUTE` for simpler grouping alongside `WETLAND_TYPE`.

## Runnable Query Recipes

```sql
-- Wetland counts and acreage by USFWS wetland type
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT WETLAND_TYPE, cowardin_system, count(*) AS polygons, round(sum(ACRES), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/usfws-bexar-wetlands.parquet')
GROUP BY 1, 2
ORDER BY total_acres DESC;
```

```sql
-- Largest lakes and wetland complexes in Bexar County
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT OBJECTID, ATTRIBUTE, WETLAND_TYPE, ACRES
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/usfws-bexar-wetlands.parquet')
ORDER BY ACRES DESC
LIMIT 20;
```

