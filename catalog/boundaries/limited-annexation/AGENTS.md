# AGENTS.md — Limited Purpose Annexation Areas

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/limited-annexation/limited-annexation.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/limited-annexation/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/940558f1447742f6805b05090eec8a32_7`
- **Key attribute columns:** `OBJECTID`, `Annexation`, `Ordinance`, `Acres`, `SqMiles`, `Name`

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
SELECT "OBJECTID", "Annexation", "Ordinance", "Acres", "SqMiles", "Name"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/limited-annexation/limited-annexation.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/limited-annexation/limited-annexation.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection limited-annexation
uv run --python 3.13 tools/enrich_all.py --collections limited-annexation
```
