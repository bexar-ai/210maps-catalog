# AGENTS.md — Bexar County 2024 Presidential Election Results by Precinct

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/collection.json`
- **Upstream source:** `https://gis-bexar.opendata.arcgis.com/`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Native polygons stored in `EPSG:2278` (NAD83 / Texas South Central, US survey feet) from Bexar County's `2024_Presidential_Results/FeatureServer/4`.
- Derived columns (`Total_Votes`, `Leading_Party`, `Dem_Margin_Pct`, `Turnout_Pct`) are computed arithmetically from official candidate totals and `Total_Registered_Voters`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "NAME", "STATESENAT", "CONG", "STATEREP", "Precinct"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
