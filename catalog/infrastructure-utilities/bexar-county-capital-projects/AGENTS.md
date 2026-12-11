# AGENTS.md — Bexar County Public Works Capital Improvement Projects (Flood & Road CIPs)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/collection.json`
- **Upstream source:** `https://www.bexar.org/1713/Public-Works`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from `maps.bexar.org/arcgis/rest/services/PW/Capital_Projects/MapServer/0` in native `EPSG:2278`.
- Personal staff contact columns (`Primary_Project_Manager`, `Primary_Proj_Mgr_Email`, `Primary_Proj_Mgr_Phone`, `Secondary_Project_Manager`, `Secondary_Proj_Mgr_Email`, `Secondary_Proj_Mgr_Phone`) are stripped during ingestion; epoch dates are converted to `YYYY-MM-DD`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "GlobalID", "Project_ID", "Location_Description", "Precinct", "From_Limit"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
