# AGENTS.md — City of San Antonio Boundary

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/cosa-boundary/cosa-boundary.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/cosa-boundary/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/59bc2e0eb44546d587b92308d756e889_1`
- **Key attribute columns:** `OBJECTID`, `Name`, `Acres`, `SqMiles`, `GlobalID`, `Shape__Area`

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
SELECT "OBJECTID", "Name", "Acres", "SqMiles", "GlobalID", "Shape__Area"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/cosa-boundary/cosa-boundary.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/cosa-boundary/cosa-boundary.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection cosa-boundary
uv run --python 3.13 tools/enrich_all.py --collections cosa-boundary
```
