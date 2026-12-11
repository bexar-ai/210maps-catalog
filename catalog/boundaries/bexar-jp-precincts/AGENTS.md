# AGENTS.md — Bexar County Justice of the Peace (JP) Precincts & Court Locations

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/collection.json`
- **Upstream source:** `https://maps.bexar.org/arcgis/rest/services/JusticeofthePeace/MapServer/1`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192` and native-CRS `bbox` struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Mirrored from `maps.bexar.org/arcgis/rest/services/JusticeofthePeace/MapServer/1` (4 precinct polygons) in native `EPSG:2278` and enriched via normalized precinct-number join from `JusticeofthePeace/MapServer/0` (4 courthouse points).
- Upstream `Precinct` strings (`1`–`4`) were standardized to `Precinct 1`–`Precinct 4` alongside numeric `precinct_number` for consistency with `bexar-constable-precincts`.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "Precinct", "precinct_number", "Judge", "court_location", "court_place"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with Bexar County ZIP Codes
SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```
