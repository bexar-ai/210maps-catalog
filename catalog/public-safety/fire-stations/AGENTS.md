# AGENTS.md — San Antonio Fire Stations

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/collection.json`
- **Upstream source:** `https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Fire_Stations/FeatureServer/0`
- **Key attribute columns:** `Name`, `Address`, `City`, `State`, `Zip`, `LAT`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:3857`
- **Units:** Web Mercator meters (`EPSG:3857`); reproject to `EPSG:2278` or `EPSG:32614` for accurate area/distance measurements.

## Quirks & Caveats

- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Name", "Address", "City", "State", "Zip", "LAT"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fire-stations/fire-stations.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:3857', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection fire-stations
uv run --python 3.13 tools/enrich_all.py --collections fire-stations
```
