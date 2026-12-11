# AGENTS.md — Bexar County Sheriff's Office (BCSO) Incidents — Rolling 30 Days

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/collection.json`
- **Upstream source:** `https://www.bexar.org/720/Sheriff`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from Bexar County's public `BCSO/Incidents/MapServer/0` service.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "IncidentDate", "IncidentNumber", "PriorityNumber", "Problem", "Division"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bcso-incidents-30d/bcso-incidents-30d.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
