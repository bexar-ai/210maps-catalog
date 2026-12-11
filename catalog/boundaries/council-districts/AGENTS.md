# AGENTS.md — City Council Districts

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/513cfef832df4b7489a2df499972401f_2`
- **Key attribute columns:** `OBJECTID`, `District`, `Name`, `SqMiles`, `GlobalID`, `Shape__Area`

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
SELECT "OBJECTID", "District", "Name", "SqMiles", "GlobalID", "Shape__Area"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Filter using GeoParquet bbox covering column before exact point-in-polygon lookup (Alamo Plaza)
SELECT District, Name, SqMiles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')
WHERE bbox.xmin <= -98.4861 AND bbox.xmax >= -98.4861
  AND bbox.ymin <= 29.4260 AND bbox.ymax >= 29.4260
  AND ST_Contains(geometry, ST_Point(-98.4861, 29.4260));
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection council-districts
uv run --python 3.13 tools/enrich_all.py --collections council-districts
```
