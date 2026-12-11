# AGENTS.md — 2012 Bond Project Points

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-points-2012/bond-project-points-2012.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-points-2012/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/daf5b791143f42ce81c9e364b52fff75_2`
- **Key attribute columns:** `OBJECTID`, `SAPNo`, `ProjectName`, `ProjectScope`, `ProjectStatus`, `ProjectManager`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "SAPNo", "ProjectName", "ProjectScope", "ProjectStatus", "ProjectManager"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-points-2012/bond-project-points-2012.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bond-project-points-2012/bond-project-points-2012.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection bond-project-points-2012
uv run --python 3.13 tools/enrich_all.py --collections bond-project-points-2012
```
