# AGENTS.md — River Improvement Overlay Districts (RIO)

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/river-improvement-overlay-districts/river-improvement-overlay-districts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/river-improvement-overlay-districts/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/a7669e5bc8ce488299d65f9c619b5f3a_9`
- **Key attribute columns:** `OBJECTID`, `Name`, `Status`, `Acres`, `OverlayCode`, `Ordinance`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `Status`

| Code | Meaning |
| --- | --- |
| `Adopted` | Adopted |
| `Proposed` | Proposed |

### Decoded Values: `OverlayCode`

| Code | Meaning |
| --- | --- |
| `RIO-1` | RIO-1 |
| `RIO-2` | RIO-2 |
| `RIO-3` | RIO-3 |
| `RIO-4` | RIO-4 |
| `RIO-5` | RIO-5 |
| `RIO-6` | RIO-6 |
| `RIO-7` | RIO-7 |
| `RIO-7A` | RIO-7A |
| `RIO-7B` | RIO-7B |
| `RIO-7C` | RIO-7C |
| `RIO-7D` | RIO-7D |
| `RIO-7E` | RIO-7E |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "Name", "Status", "Acres", "OverlayCode", "Ordinance"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/river-improvement-overlay-districts/river-improvement-overlay-districts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/river-improvement-overlay-districts/river-improvement-overlay-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection river-improvement-overlay-districts
uv run --python 3.13 tools/enrich_all.py --collections river-improvement-overlay-districts
```
