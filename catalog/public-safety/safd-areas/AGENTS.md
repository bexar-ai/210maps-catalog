# AGENTS.md — SAFD Response Areas

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-areas/safd-areas.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-areas/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/11246c229267457e9bf55ae5649cf0e8_0`
- **Key attribute columns:** `OBJECTID`, `NAME`, `BATCODE`, `BATTALION`, `Shape__Area`, `Shape__Length`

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
SELECT "OBJECTID", "NAME", "BATCODE", "BATTALION", "Shape__Area", "Shape__Length"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-areas/safd-areas.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-areas/safd-areas.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection safd-areas
uv run --python 3.13 tools/enrich_all.py --collections safd-areas
```
