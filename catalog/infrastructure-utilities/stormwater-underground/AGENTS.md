# AGENTS.md — Underground Stormwater Pipes

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/stormwater-underground/stormwater-underground.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/stormwater-underground/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/f876b74cf3e1469cb5aeed93e488b5b6_0`
- **Key attribute columns:** `OBJECTID`, `UG_CartID`, `Width_Feet`, `Height_Feet`, `Diameter_Inches`, `Material`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `Material`

| Code | Meaning |
| --- | --- |
| `Asbestos Cement` | Asbestos Cement |
| `Brick` | Brick |
| `Cast Iron` | Cast Iron |
| `Clay Tile` | Clay Tile |
| `Concrete` | Concrete |
| `Concrete Pipe non-reinforced` | Concrete Pipe non-reinforced |
| `Concrete Segments bolted` | Concrete Segments bolted |
| `Concrete Segments unbolted` | Concrete Segments unbolted |
| `Corrugated Aluminum Pipe` | Corrugated Aluminum Pipe |
| `Corrugated Metal Pipe` | Corrugated Metal Pipe |
| `Ductile Iron Pipe` | Ductile Iron Pipe |
| `Fiberglass Reinforced Pipe` | Fiberglass Reinforced Pipe |
| `Glass Reinforced Cement` | Glass Reinforced Cement |
| `Pitch Fiber Orangeburg` | Pitch Fiber Orangeburg |
| `Plastic-Steel Composite` | Plastic-Steel Composite |
| `Polyethylene` | Polyethylene |
| `Polypropylene` | Polypropylene |
| `Polyvinyl Chloride` | Polyvinyl Chloride |
| `Pre Stressed Concrete Cylinder Pipe` | Pre Stressed Concrete Cylinder Pipe |
| `Reinforced Concrete Box` | Reinforced Concrete Box |
| `Reinforced Concrete Pipe` | Reinforced Concrete Pipe |
| `Reinforced Plastic Pipe-Truss Pipe` | Reinforced Plastic Pipe-Truss Pipe |
| `Segmented Block` | Segmented Block |
| `Steel Pipe` | Steel Pipe |
| `Transite Pipe` | Transite Pipe |
| `Unknown` | Unknown |
| `Vitrified Clay Pipe` | Vitrified Clay Pipe |
| `Wood` | Wood |
| `Other` | Other |

### Decoded Values: `StructureType`

| Code | Meaning |
| --- | --- |
| `French Drain` | French Drain |
| `Multi Box Culvert` | Multi Box Culvert |
| `Pipe` | Pipe |
| `Single Box Culvert` | Single Box Culvert |
| `Slot Drain` | Slot Drain |
| `Unknown` | Unknown |
| `Cap` | Cap |
| `Egg Shaped` | Egg Shaped |

### Decoded Values: `StructureShape`

| Code | Meaning |
| --- | --- |
| `Arched` | Arched |
| `Barrel` | Barrel |
| `Circular` | Circular |
| `Egg Shaped` | Egg Shaped |
| `Elliptical` | Elliptical |
| `Horseshoe` | Horseshoe |
| `Oval` | Oval |
| `Rectangular` | Rectangular |
| `Square` | Square |
| `Trapezoidal` | Trapezoidal |
| `U-Shaped` | U-Shaped |
| `Unknown` | Unknown |

### Decoded Values: `UndergroundType`

| Code | Meaning |
| --- | --- |
| `Main` | Main |
| `Lateral` | Lateral |
| `Culvert Crossing` | Culvert Crossing |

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
SELECT "OBJECTID", "UG_CartID", "Width_Feet", "Height_Feet", "Diameter_Inches", "Material"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/stormwater-underground/stormwater-underground.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/stormwater-underground/stormwater-underground.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection stormwater-underground
uv run --python 3.13 tools/enrich_all.py --collections stormwater-underground
```
