# AGENTS.md — Stormwater Manholes

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/74b1198f01734d9a946300774db87740_0`
- **Key attribute columns:** `OBJECTID`, `MH_CartID`, `CoverSize`, `LocationType`, `InvertElevation`, `RimToInvert`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `CoverSize`

| Code | Meaning |
| --- | --- |
| `0` | 0 |
| `16.5` | 16.5 |
| `18` | 18 |
| `18.125` | 18.125 |
| `18.5` | 18.5 |
| `19` | 19 |
| `19.5` | 19.5 |
| `20` | 20 |
| `21.5` | 21.5 |
| `22` | 22 |
| `23` | 23 |
| `23.5` | 23.5 |
| `23.75` | 23.75 |
| `24` | 24 |
| `24.25` | 24.25 |
| `24.5` | 24.5 |
| `25` | 25 |
| `25.25` | 25.25 |
| `25.5` | 25.5 |
| `25.625` | 25.625 |
| `26` | 26 |
| `26.5` | 26.5 |
| `27` | 27 |
| `27.5` | 27.5 |
| `39` | 39 |
| `48` | 48 |
| `60` | 60 |
| `72` | 72 |
| `96` | 96 |

### Decoded Values: `LocationType`

| Code | Meaning |
| --- | --- |
| `Main Access` | Main Access |
| `Inlet Access` | Inlet Access |
| `Node` | Node |

### Decoded Values: `RiserMaterial`

| Code | Meaning |
| --- | --- |
| `Brick` | Brick |
| `Poured` | Poured |
| `Precast` | Precast |
| `Unknown` | Unknown |

### Decoded Values: `CoverType`

| Code | Meaning |
| --- | --- |
| `Bolted` | Bolted |
| `Gasketed` | Gasketed |
| `Solid` | Solid |
| `Vented` | Vented |

### Decoded Values: `SurfaceType`

| Code | Meaning |
| --- | --- |
| `Asphalt` | Asphalt |
| `Concrete Collar` | Concrete Collar |
| `Gravel` | Gravel |
| `Concrete_Pavement` | Concrete_Pavement |
| `Dirt_Grass` | Dirt_Grass |
| `Brick` | Brick |

### Decoded Values: `Jurisdiction`

| Code | Meaning |
| --- | --- |
| `Alamo Heights` | Alamo Heights |
| `Atascosa County` | Atascosa County |
| `Balcones Heights` | Balcones Heights |
| `Bandera County` | Bandera County |
| `Bexar County` | Bexar County |
| `Boerne` | Boerne |
| `Bulverde` | Bulverde |
| `Camp Bullis` | Camp Bullis |
| `Camp Stanley` | Camp Stanley |
| `Castle Hills` | Castle Hills |
| `China Grove` | China Grove |
| `Cibolo` | Cibolo |
| `Comal County` | Comal County |
| `Converse` | Converse |
| `Elmendorf` | Elmendorf |
| `ETJ San Antonio` | ETJ San Antonio |
| `Fair Oaks Ranch` | Fair Oaks Ranch |
| `Ft Sam Houston` | Ft Sam Houston |
| `Garden Ridge` | Garden Ridge |
| `Grey Forest` | Grey Forest |
| `Guadalupe County` | Guadalupe County |
| `Helotes` | Helotes |
| `Hill Country Village` | Hill Country Village |
| `Hollywood Park` | Hollywood Park |
| `Kendall County` | Kendall County |
| `Kirby` | Kirby |
| `La Coste` | La Coste |
| `La Vernia` | La Vernia |
| `Lackland AFB` | Lackland AFB |
| `Lackland AFB Annex` | Lackland AFB Annex |
| `Leon Valley` | Leon Valley |
| `Live Oak` | Live Oak |
| `Lytle` | Lytle |
| `Marion` | Marion |
| `Martindale Army Air Field` | Martindale Army Air Field |
| `Medina County` | Medina County |
| `New Berlin` | New Berlin |
| `New Braunfels` | New Braunfels |
| `Olmos Park` | Olmos Park |
| `Randolph AFB` | Randolph AFB |
| `Saint Hedwig` | Saint Hedwig |
| `San Antonio` | San Antonio |
| `Sandy Oaks` | Sandy Oaks |
| `Santa Clara` | Santa Clara |
| `Schertz` | Schertz |
| `Seguin` | Seguin |
| `Selma` | Selma |
| `Shavano Park` | Shavano Park |
| `Somerset` | Somerset |
| `Terrell Hills` | Terrell Hills |
| `Universal City` | Universal City |
| `Von Ormy` | Von Ormy |
| `Wilson County` | Wilson County |
| `Windcrest` | Windcrest |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "MH_CartID", "CoverSize", "LocationType", "InvertElevation", "RimToInvert"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/manholes/manholes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection manholes
uv run --python 3.13 tools/enrich_all.py --collections manholes
```
