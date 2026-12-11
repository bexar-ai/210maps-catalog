# AGENTS.md — Stormwater Outfalls

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/08237b447aec4271b725d52bbb9d2233_0`
- **Key attribute columns:** `OBJECTID`, `CartID`, `OutfallType`, `Material`, `Width`, `Height`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `OutfallType`

| Code | Meaning |
| --- | --- |
| `Chute` | Chute |
| `Flume` | Flume |
| `Multi Box Culvert` | Multi Box Culvert |
| `Pipe` | Pipe |
| `Single Box Culvert` | Single Box Culvert |
| `Other` | Other |
| `Unknown` | Unknown |

### Decoded Values: `Material`

| Code | Meaning |
| --- | --- |
| `Brick` | Brick |
| `Cast Iron` | Cast Iron |
| `Clay` | Clay |
| `Corrugated Metal Pipe` | Corrugated Metal Pipe |
| `Concrete` | Concrete |
| `Corrugated Polyethylene Pipe` | Corrugated Polyethylene Pipe |
| `High Density Polyethylene Pipe` | High Density Polyethylene Pipe |
| `Polyvinyl Chloride` | Polyvinyl Chloride |
| `Reinforced Concrete Pipe` | Reinforced Concrete Pipe |
| `Steel` | Steel |
| `Steel Around PVC` | Steel Around PVC |
| `Other` | Other |
| `Unknown` | Unknown |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "CartID", "OutfallType", "Material", "Width", "Height"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/outfalls/outfalls.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection outfalls
uv run --python 3.13 tools/enrich_all.py --collections outfalls
```
