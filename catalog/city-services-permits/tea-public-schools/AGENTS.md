# AGENTS.md — Texas Education Agency Public & Charter Schools (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/collection.json`
- **Upstream source:** `https://schoolsdata2-tea-texas.opendata.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Filtered to Bexar County (`USER_County_Name LIKE '%BEXAR%'`) from TEA's statewide `Schools_2023_to_2024` FeatureServer; redundant ArcGIS geocoder metadata columns trimmed while retaining all substantive TEA campus attributes.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "ObjectID", "USER_County_Number", "USER_County_Name", "USER_ESC_Region_Served", "USER_ESC_Region_PEIMS", "USER_ESC_Region_Geographic"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with City Council Districts
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```
