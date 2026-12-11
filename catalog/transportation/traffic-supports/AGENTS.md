# AGENTS.md — Traffic Sign Supports

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/traffic-supports/traffic-supports.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/traffic-supports/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/0d0ff2b574d749e7a035727851157546_0`
- **Key attribute columns:** `OBJECTID`, `SS_CartID`, `SupportType`, `SupportHeightFeet`, `MastArmType`, `BoltMastArmLenghtFeet`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `SupportType`

| Code | Meaning |
| --- | --- |
| `Aluminum` | Aluminum |
| `Concrete` | Concrete |
| `Decorative Lamp Post` | Decorative Lamp Post |
| `Double Galvanized Square Steel` | Double Galvanized Square Steel |
| `Double Metal` | Double Metal |
| `Fiberglass` | Fiberglass |
| `Galvanized Square Steel` | Galvanized Square Steel |
| `I-Beam` | I-Beam |
| `Large Pedestal Pole` | Large Pedestal Pole |
| `Mast Arm` | Mast Arm |
| `Other` | Other |
| `Small Pedestrian Pole` | Small Pedestrian Pole |
| `Span Wire` | Span Wire |
| `Steel` | Steel |
| `Street Light` | Street Light |
| `U-Channel` | U-Channel |
| `Unknown` | Unknown |
| `Wall or Building` | Wall or Building |
| `Wood` | Wood |
| `Round Metal` | Round Metal |
| `Vertical Delineator` | Vertical Delineator |

### Decoded Values: `MastArmType`

| Code | Meaning |
| --- | --- |
| `Single` | Single |
| `Double` | Double |
| `NA` | NA |
| `Unknown` | Unknown |

### Decoded Values: `SchoolFlasher`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |
| `TBD` | TBD |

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
SELECT "OBJECTID", "SS_CartID", "SupportType", "SupportHeightFeet", "MastArmType", "BoltMastArmLenghtFeet"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/traffic-supports/traffic-supports.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/traffic-supports/traffic-supports.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection traffic-supports
uv run --python 3.13 tools/enrich_all.py --collections traffic-supports
```
