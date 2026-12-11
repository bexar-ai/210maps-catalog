# AGENTS.md — Neighborhood Conservation Districts

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/neighborhood-conservation-districts/neighborhood-conservation-districts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/neighborhood-conservation-districts/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/a531a2be7ba24e9f899be9e9b41ef801_0`
- **Key attribute columns:** `OBJECTID`, `ID`, `Name`, `Ordinance`, `OrdinanceDate`, `GlobalID`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `OverlayCode`

| Code | Meaning |
| --- | --- |
| `NCD-1` | NCD-1 |
| `NCD-2` | NCD-2 |
| `NCD-3` | NCD-3 |
| `NCD-4` | NCD-4 |
| `NCD-5` | NCD-5 |
| `NCD-6` | NCD-6 |
| `NCD-7` | NCD-7 |
| `NCD-8` | NCD-8 |
| `NCD-9` | NCD-9 |

### Decoded Values: `Status`

| Code | Meaning |
| --- | --- |
| `Adopted` | Adopted |
| `Proposed` | Proposed |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "ID", "Name", "Ordinance", "OrdinanceDate", "GlobalID"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/neighborhood-conservation-districts/neighborhood-conservation-districts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/neighborhood-conservation-districts/neighborhood-conservation-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection neighborhood-conservation-districts
uv run --python 3.13 tools/enrich_all.py --collections neighborhood-conservation-districts
```
