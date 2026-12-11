# AGENTS.md — Master Development Plans (MDP)

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/b4fd8c22e02e48dbb458935ba0916959_0`
- **Key attribute columns:** `OBJECTID`, `MDPID`, `MDPName`, `AmendmentID`, `Received`, `Accepted`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `Validity`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |

### Decoded Values: `Aquifer`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |

### Decoded Values: `CCD`

| Code | Meaning |
| --- | --- |
| `OCL` | Outside City Limits |
| `1` | 1 |
| `2` | 2 |
| `3` | 3 |
| `4` | 4 |
| `5` | 5 |
| `6` | 6 |
| `7` | 7 |
| `8` | 8 |
| `9` | 9 |
| `10` | 10 |
| `OCL/1` | OCL/1 |
| `OCL/2` | OCL/2 |
| `OCL/3` | OCL/3 |
| `OCL/4` | OCL/4 |
| `OCL/5` | OCL/5 |
| `OCL/6` | OCL/6 |
| `OCL/7` | OCL/7 |
| `OCL/8` | OCL/8 |
| `OCL/9` | OCL/9 |
| `OCL/10` | OCL/10 |

### Decoded Values: `Landuse`

| Code | Meaning |
| --- | --- |
| `Comm` | Commercial |
| `Comm/MF` | Commercial/MultiFamily |
| `Industrial` | Industrial |
| `MF` | MultiFamily |
| `Res` | Residential |
| `Res/Comm` | Residential/Commercial |
| `Res/MF` | Residential/MultiFamily |
| `Res/MF/Comm` | Residential/MultiFamily/Commercial |
| `Exempt` | Exempt |

### Decoded Values: `Completed`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "MDPID", "MDPName", "AmendmentID", "Received", "Accepted"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection master-development-plans
uv run --python 3.13 tools/enrich_all.py --collections master-development-plans
```
