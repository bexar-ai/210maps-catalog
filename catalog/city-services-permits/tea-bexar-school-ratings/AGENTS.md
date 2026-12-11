# AGENTS.md — TEA Bexar County A–F School Accountability Ratings (SY 2024–2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Joined `data.texas.gov` Socrata table `nui6-x374` (`upper(county)='BEXAR'`) on 9-digit `campus_number` (CDCN) against TEA GIS `districts_schools_2026_1105` (486 in-county matches) with fallback coordinates from TEA AskTED (34 matches) for 100% (520/520) coverage of Bexar-located campuses.
- Economically disadvantaged and Emergent Bilingual proportions were converted from 0–1 ratios to 0–100 percentages (`economically_disadvantaged_pct`, `emergent_bilingual_pct`).

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "campus_number", "campus_name", "district_number", "district_name", "school_type", "grades_served"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bounding-box pruned query (downtown San Antonio)
SELECT "campus_number", "campus_name", "district_number", "district_name", "school_type", "grades_served"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet')
WHERE bbox.xmin <= -98.48 AND bbox.xmax >= -98.50
  AND bbox.ymin <= 29.44 AND bbox.ymax >= 29.42
LIMIT 25;
```
