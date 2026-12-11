# AGENTS.md — SmartSA Street Light Sensors — Ambient Sound Level

Published by the City of San Antonio Office of Innovation under the SmartSA pilot program, recording streetlight-mounted ambient noise and decibel levels across pilot corridors.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-sound-level/smart-streetlights-sound-level.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-sound-level/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/street-light-sensor-data`
- **Key attribute columns:** `_id`, `DateTime`, `Sensor_id`, `Vendor`, `SensorModel`, `Zone`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.

## Quirks & Caveats

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "_id", "DateTime", "Sensor_id", "Vendor", "SensorModel", "Zone"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-sound-level/smart-streetlights-sound-level.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-sound-level/smart-streetlights-sound-level.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection smart-streetlights-sound-level
uv run --python 3.13 tools/enrich_all.py --collections smart-streetlights-sound-level
```
