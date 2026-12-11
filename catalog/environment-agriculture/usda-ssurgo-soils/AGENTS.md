# AGENTS.md — USDA NRCS SSURGO Soil Survey (Bexar County TX029)

Complete countywide USDA Natural Resources Conservation Service (NRCS) Soil Survey Geographic (SSURGO) dataset for Bexar County (`TX029`): 6,090 soil map-unit polygons across 78 soil map units enriched with drainage class, hydrologic soil group (runoff potential), prime farmland classification, shrink-swell dwelling/foundation ratings, flooding frequency, available water storage, bedrock depth, and USDA soil taxonomic order.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/collection.json`
- **Upstream source:** `https://sdmdataaccess.sc.egov.usda.gov/Tabular/post.rest`
- **Key attribute columns:** `mupolygonkey`, `areasymbol`, `musym`, `mukey`, `muname`, `mukind`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Stored in `EPSG:4326` (WGS84) with `poly_acres` pre-computed in `EPSG:2278`. `wtdepannmin` and `wtdepaprjunmin` are 100% NULL in `TX029` (deep water tables >200 cm in Bexar County); `brockdepmin` is populated only where shallow bedrock occurs within 200 cm (23.1% of polygons, mainly Hill Country limestone).
- Dominant component taxonomy (`taxorder`, `taxclname`) and corrosion ratings (`corcon`, `corsteel`) come from the highest-percentage component (`comppct_r`) of each map unit.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick preview
SELECT "mupolygonkey", "areasymbol", "musym", "mukey", "muname", "mukind"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bexar County acreage by Hydrologic Soil Group and dwelling foundation limitation
SELECT hydgrpdcd, engdwobdcd, count(*) AS polygons, ROUND(SUM(poly_acres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet')
GROUP BY 1, 2
ORDER BY total_acres DESC;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join against San Antonio City Council Districts (both EPSG:4326)
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
