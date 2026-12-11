# AGENTS.md — IMP Alley Projects (Points)

Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-alley-points/imp-alley-points.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-alley-points/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/d18099f347d94e36be0c55996db6aa73_10`
- **Key attribute columns:** `OBJECTID`, `SMPProjectID`, `SegmentCount`, `ProjectCategory`, `ProjectType`, `FiscalYear`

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
SELECT "OBJECTID", "SMPProjectID", "SegmentCount", "ProjectCategory", "ProjectType", "FiscalYear"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-alley-points/imp-alley-points.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/imp-alley-points/imp-alley-points.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection imp-alley-points
uv run --python 3.13 tools/enrich_all.py --collections imp-alley-points
```
