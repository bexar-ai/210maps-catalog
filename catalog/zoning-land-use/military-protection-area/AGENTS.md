# AGENTS.md — Military Protection Area (MPA)

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/military-protection-area/military-protection-area.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/military-protection-area/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/a86e4ca81b244ce997eb1f84530080f9_7`
- **Key attribute columns:** `OBJECTID`, `OverlayCode`, `Name`, `Ordinance`, `Status`, `GlobalID`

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
| `ETJMPA-1` | ETJMPA-1 |
| `ETJMPA-2` | ETJMPA-2 |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "OverlayCode", "Name", "Ordinance", "Status", "GlobalID"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/military-protection-area/military-protection-area.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/military-protection-area/military-protection-area.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection military-protection-area
uv run --python 3.13 tools/enrich_all.py --collections military-protection-area
```
