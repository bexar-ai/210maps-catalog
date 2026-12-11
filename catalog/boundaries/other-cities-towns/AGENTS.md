# AGENTS.md — Other Cities and Towns in Bexar County

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/other-cities-towns/other-cities-towns.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/other-cities-towns/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/670799c7fb4c4d549877a462b25ef557_5`
- **Key attribute columns:** `OBJECTID`, `Name`, `Acres`, `SqMiles`, `Shape__Area`, `Shape__Length`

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
SELECT "OBJECTID", "Name", "Acres", "SqMiles", "Shape__Area", "Shape__Length"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/other-cities-towns/other-cities-towns.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/other-cities-towns/other-cities-towns.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection other-cities-towns
uv run --python 3.13 tools/enrich_all.py --collections other-cities-towns
```
