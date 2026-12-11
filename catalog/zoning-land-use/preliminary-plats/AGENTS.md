# AGENTS.md — Preliminary Plats

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/preliminary-plats/preliminary-plats.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/preliminary-plats/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/35884ac9a5d2407b8a19511eba3e8264_2`
- **Key attribute columns:** `OBJECTID`, `PlatNumber`, `PlatName`, `created_date`, `last_edited_date`, `Shape__Area`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:6588`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:6588', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:6588` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "PlatNumber", "PlatName", "created_date", "last_edited_date", "Shape__Area"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/preliminary-plats/preliminary-plats.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/preliminary-plats/preliminary-plats.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:6588', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection preliminary-plats
uv run --python 3.13 tools/enrich_all.py --collections preliminary-plats
```
