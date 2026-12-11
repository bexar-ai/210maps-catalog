# AGENTS.md — USFWS Endangered Species Final Critical Habitat (Bexar County)

All 9 U.S. Fish and Wildlife Service (USFWS) Final Endangered Species Act (ESA) Critical Habitat feature polygons intersecting Bexar County, covering 8 federally endangered Bexar County karst cave invertebrates (Robber Baron Cave Meshweaver, Madla Cave Meshweaver, Government Canyon Bat Cave Spider & Meshweaver, Helotes Mold Beetle, Cokendolpher Cave Harvestman, Rhadine exilis, and Rhadine infernalis) and 1 endangered plant (Bracted Twistflower).

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/usfws-bexar-critical-habitat.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/collection.json`
- **Upstream source:** `https://services.arcgis.com/QVENGdaPbd4LUkLV/arcgis/rest/services/USFWS_Critical_Habitat/FeatureServer/0`
- **Key attribute columns:** `comname`, `sciname`, `species_group`, `listing_status`, `fedreg`, `pubdate`, `area_acres`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Filtered spatially to Final Critical Habitat polygons intersecting Bexar County; multi-county polygons (e.g., Edwards Aquifer springs species) retain their full upstream geometry.
- Upstream USFWS boilerplate strings (`Please check current species specific shapefile`) were converted to `NULL` for clean filtering.

## Runnable Query Recipes

```sql
-- List all Bexar County endangered species critical habitat designations
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT comname, sciname, species_group, fedreg, pubdate, area_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/usfws-bexar-critical-habitat.parquet')
ORDER BY area_acres DESC;
```

```sql
-- Counts by species ecological group
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT species_group, count(*) AS designations
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/usfws-bexar-critical-habitat.parquet')
GROUP BY 1
ORDER BY designations DESC;
```

