# AGENTS.md — SAPD Bike Patrol Districts

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-bike-patrol-districts/sapd-bike-patrol-districts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-bike-patrol-districts/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/3d8cd3600cb24d5587e1b78729aa8854_0`
- **Key attribute columns:** `OBJECTID`, `DISTRICT`, `SQUAREMILES`, `created_date`, `Shape__Area`, `Shape__Length`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.

## Quirks & Caveats

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "DISTRICT", "SQUAREMILES", "created_date", "Shape__Area", "Shape__Length"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-bike-patrol-districts/sapd-bike-patrol-districts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-bike-patrol-districts/sapd-bike-patrol-districts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection sapd-bike-patrol-districts
uv run --python 3.13 tools/enrich_all.py --collections sapd-bike-patrol-districts
```
