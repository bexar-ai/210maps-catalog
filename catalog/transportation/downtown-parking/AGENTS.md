# AGENTS.md — Downtown Public Parking Facilities

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/collection.json`
- **Upstream source:** `https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Downtown_ParkingREV2/FeatureServer/0`
- **Key attribute columns:** `FID`, `ObjectID_1`, `Name`, `Address`, `City`, `State`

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
SELECT "FID", "ObjectID_1", "Name", "Address", "City", "State"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/downtown-parking/downtown-parking.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:3857', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection downtown-parking
uv run --python 3.13 tools/enrich_all.py --collections downtown-parking
```
