# AGENTS.md — Stormwater Channels

Published by the City of San Antonio Public Works Department (PWD) Storm Water Division covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-channels/storm-channels.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-channels/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/8799ae8b65564a0595417304d4927c8d_0`
- **Key attribute columns:** `OBJECTID`, `CC_CartID`, `ChannelType`, `ChannelSubType`, `ChannelName`, `ProjectName`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `ChannelType`

| Code | Meaning |
| --- | --- |
| `Concrete` | Concrete |
| `Earthen` | Earthen |
| `Natural` | Natural |
| `Unknown` | Unknown |

### Decoded Values: `ChannelSubType`

| Code | Meaning |
| --- | --- |
| `Bar Ditch` | Bar Ditch |
| `Irregular` | Irregular |
| `Pilot` | Pilot |
| `Trapezoidal` | Trapezoidal |
| `U-Shape` | U-Shape |
| `V-Swell` | V-Swell |
| `Unknown` | Unknown |

### Decoded Values: `WatershedName`

| Code | Meaning |
| --- | --- |
| `Atascosa River` | Atascosa River |
| `Cibolo Creek` | Cibolo Creek |
| `Leon Creek` | Leon Creek |
| `Lower San Antonio` | Lower San Antonio |
| `Medina River` | Medina River |
| `Salado Creek` | Salado Creek |
| `Upper San Antonio` | Upper San Antonio |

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
SELECT "OBJECTID", "CC_CartID", "ChannelType", "ChannelSubType", "ChannelName", "ProjectName"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-channels/storm-channels.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/storm-channels/storm-channels.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection storm-channels
uv run --python 3.13 tools/enrich_all.py --collections storm-channels
```
