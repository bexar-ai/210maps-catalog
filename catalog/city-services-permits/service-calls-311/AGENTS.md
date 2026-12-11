# AGENTS.md — 311 Service Calls

Published by San Antonio 311 Customer Service (311SA) logging non-emergency municipal service requests across Solid Waste, Animal Care, Public Works, Code Enforcement, and Parks.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/service-calls`
- **Key attribute columns:** `CASEID`, `OPENEDDATETIME`, `SLA_Date`, `CLOSEDDATETIME`, `Late (Yes/No)`, `Dept`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream `allservicecalls.csv` mixes `EPSG:2278` (Texas South Central feet, ~2.1e6 / 1.37e7) and `EPSG:4326` (WGS84 lon/lat, ~-98.5 / 29.4) in the same `XCOORD`/`YCOORD` columns; ingestion detects per-row coordinate system and normalizes all valid points into a single consistent CRS.


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "CASEID", "OPENEDDATETIME", "SLA_Date", "CLOSEDDATETIME", "Late (Yes/No)", "Dept"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection service-calls-311
uv run --python 3.13 tools/enrich_all.py --collections service-calls-311
```
