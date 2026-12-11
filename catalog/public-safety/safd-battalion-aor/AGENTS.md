# AGENTS.md — SAFD Battalion Areas of Responsibility

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-battalion-aor/safd-battalion-aor.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-battalion-aor/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/fa4cae7dcf7845ef9ba62abf10d939c4_0`
- **Key attribute columns:** `OBJECTID`, `BATTALION`, `SQMILES`, `created_date`, `Shape__Area`, `Shape__Length`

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
SELECT "OBJECTID", "BATTALION", "SQMILES", "created_date", "Shape__Area", "Shape__Length"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-battalion-aor/safd-battalion-aor.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-battalion-aor/safd-battalion-aor.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection safd-battalion-aor
uv run --python 3.13 tools/enrich_all.py --collections safd-battalion-aor
```
