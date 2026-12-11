# AGENTS.md — School Zones

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/school-zones/school-zones.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/school-zones/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/af1773bbb944417e9b187bd836125a52_0`
- **Key attribute columns:** `OBJECTID`, `SZ_CartID`, `ZoneType`, `WarningType`, `BeaconAssembly`, `SchoolName`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:6588`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:6588', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:6588` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `ZoneType`

| Code | Meaning |
| --- | --- |
| `Regulatory` | Regulatory |
| `Warning with Advisory Speed` | Warning with Advisory Speed |
| `Warning without Advisory Speed` | Warning without Advisory Speed |

### Decoded Values: `WarningType`

| Code | Meaning |
| --- | --- |
| `Beacons` | Beacons |
| `Static` | Static |

### Decoded Values: `BeaconAssembly`

| Code | Meaning |
| --- | --- |
| `Mast Arm` | Mast Arm |
| `Road Side` | Road Side |
| `NA` | NA |
| `SpanWire` | Spanwire |
| `Other` | Other |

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

### Decoded Values: `Regulatory`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |
| `TBD` | TBD |

### Decoded Values: `MaintenanceResponsibility`

| Code | Meaning |
| --- | --- |
| `Alamo Heights` | Alamo Heights |
| `Atascosa County` | Atascosa County |
| `Balcones Heights` | Balcones Heights |
| `Bandera County` | Bandera County |
| `Bexar County` | Bexar County |
| `Boerne` | Boerne |
| `Brooks Development Authority` | Brooks Development Authority |
| `Bulverde` | Bulverde |
| `Camp Bullis` | Camp Bullis |
| `Camp Stanley` | Camp Stanley |
| `Castle Hills` | Castle Hills |
| `China Grove` | China Grove |
| `Cibolo` | Cibolo |
| `City Public Service Energy` | City Public Service Energy |
| `Comal County` | Comal County |
| `Converse` | Converse |
| `COSA - Aviation Dept` | COSA - Aviation Dept |
| `COSA - Building and Equipment Services Dept` | COSA - Building and Equipment Services Dept |
| `COSA - Center City Development and Operations Dept` | COSA - Center City Development and Operations Dept |
| `COSA - Convention and Sports Facilities` | COSA - Convention and Sports Facilities |
| `COSA - Development Services Dept` | COSA - Development Services Dept |
| `COSA - Parks and Recreation Dept` | COSA - Parks and Recreation Dept |
| `COSA - Public Works Dept` | COSA - Public Works Dept |
| `Developer` | Developer |
| `Elmendorf` | Elmendorf |
| `Fair Oaks Ranch` | Fair Oaks Ranch |
| `Ft Sam Houston` | Ft Sam Houston |
| `Garden Ridge` | Garden Ridge |
| `Grey Forest` | Grey Forest |
| `Guadalupe County` | Guadalupe County |
| `Helotes` | Helotes |
| `Hill Country Village` | Hill Country Village |
| `Hollywood Park` | Hollywood Park |
| `Home Owner Association` | Home Owner Association |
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
| `New Berlin` | New Berlin |
| `New Braunfels` | New Braunfels |
| `Olmos Park` | Olmos Park |
| `Port Authority of San Antonio` | Port Authority of San Antonio |
| `Private` | Private |
| `Property Owner` | Property Owner |
| `Railroad` | Railroad |
| `Randolph AFB` | Randolph AFB |
| `Saint Hedwig` | Saint Hedwig |
| `San Antonio Housing Authority` | San Antonio Housing Authority |
| `San Antonio River Authority` | San Antonio River Authority |
| `San Antonio Water System` | San Antonio Water System |
| `Sandy Oaks` | Sandy Oaks |
| `Santa Clara` | Santa Clara |
| `Schertz` | Schertz |

### Decoded Values: `Status`

| Code | Meaning |
| --- | --- |
| `Active` | Active |
| `Inactive` | Inactive |
| `TBD` | TBD |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "SZ_CartID", "ZoneType", "WarningType", "BeaconAssembly", "SchoolName"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/school-zones/school-zones.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/school-zones/school-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:6588', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection school-zones
uv run --python 3.13 tools/enrich_all.py --collections school-zones
```
