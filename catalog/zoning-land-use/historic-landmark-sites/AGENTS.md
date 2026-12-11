# AGENTS.md — Historic Landmark Sites

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/f34008c57d7a447aa5741849fbc454c9_0`
- **Key attribute columns:** `OBJECTID`, `LandMarkId`, `CommonName`, `StreetNumber`, `StreetName`, `Designation`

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
| `AHOD-1` | AHOD-1 |
| `ERZD` | ERZD |
| `H` | H |
| `HL` | HL |
| `MAOZ-1` | MAOZ-1 |
| `MAOZ-0` | MAOZ-0 |
| `MAOZ-2` | MAOZ-2 |
| `MC-1` | MC-1 |
| `MC-2` | MC-2 |
| `MC-3` | MC-3 |
| `MLOD-1` | MLOD-1 |
| `MPOD-1` | MPOD-1 |
| `MPOD-2` | MPOD-2 |
| `MPOD-3` | MPOD-3 |
| `MPOD-4` | MPOD-4 |
| `MSAO-1` | MSAO-1 |
| `NCD-1` | NCD-1 |
| `NCD-2` | NCD-2 |
| `NCD-3` | NCD-3 |
| `NCD-4` | NCD-4 |
| `NCD-5` | NCD-5 |
| `NCD-6` | NCD-6 |
| `NCD-7` | NCD-7 |
| `NCD-8` | NCD-8 |
| `NCD-9` | NCD-9 |
| `PC-1` | PC-1 |
| `GC-1` | GC-1 |
| `RIO-1` | RIO-1 |
| `RIO-2` | RIO-2 |
| `RIO-3` | RIO-3 |
| `RIO-4` | RIO-4 |
| `RIO-5` | RIO-5 |
| `RIO-6` | RIO-6 |
| `IH-1` | IH-1 |
| `EP-1` | EP-1 |
| `UCD-1` | UCD-1 |
| `UC-1` | UC-1 |
| `UC-2` | UC-2 |
| `UC-3` | UC-3 |
| `UC-4` | UC-4 |
| `UC-5` | UC-5 |
| `UC-6` | UC-6 |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "LandMarkId", "CommonName", "StreetNumber", "StreetName", "Designation"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection historic-landmark-sites
uv run --python 3.13 tools/enrich_all.py --collections historic-landmark-sites
```
