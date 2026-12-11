# AGENTS.md — TX HHSC Licensed Childcare Facilities (Bexar County)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Sourced from `data.texas.gov/resource/bc5r-88dy.json` (`upper(county)='BEXAR'`). Commercial centers and agencies were geocoded via TX HHSC coordinates, US Census Batch Geocoder, and Bexar County Address Points (`geocode_source` documents exact provenance).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "operation_id", "operation_number", "operation_name", "operation_type", "operation_status", "type_of_issuance"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "operation_id", "operation_number", "operation_name", "operation_type", "operation_status", "type_of_issuance"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
