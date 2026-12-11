# AGENTS.md — Park Trails

Published by the City of San Antonio Parks and Recreation Department covering municipal parks, greenway trails, trailheads, and shared-use school park (SPark) sites.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/8fd478b2a1f047dc93b9d50e13a8d412_0`
- **Key attribute columns:** `OBJECTID`, `Trail_ID`, `TrailType`, `TrailSubtype`, `TrailName`, `TrailMiles`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `TrailType`

| Code | Meaning |
| --- | --- |
| `Bridge` | Bridge |
| `Connector` | Connector |
| `Park Road` | Park Road |
| `Sidewalk` | Sidewalk |
| `Trail` | Trail |

### Decoded Values: `TrailSubtype`

| Code | Meaning |
| --- | --- |
| `Aggregate` | Aggregate |
| `Asphalt` | Asphalt |
| `Concrete` | Concrete |
| `Mulch` | Mulch |
| `Natural` | Natural |
| `Pavers` | Pavers |
| `Rubberized` | Rubberized |
| `Unknown` | Unknown |
| `Wood` | Wood |

### Decoded Values: `TrailSource`

| Code | Meaning |
| --- | --- |
| `Imagery` | Imagery |
| `Parks Staff` | Parks Staff |
| `AsBuilt Planset` | As-Built or Planset |
| `MPO` | Alamo Area Metropolitan Planning Organization |
| `COSA ITSD GIS Public Safety` | COSA ITSG GIS Public Safety |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "Trail_ID", "TrailType", "TrailSubtype", "TrailName", "TrailMiles"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection park-trails
uv run --python 3.13 tools/enrich_all.py --collections park-trails
```
