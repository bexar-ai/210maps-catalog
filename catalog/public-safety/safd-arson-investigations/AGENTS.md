# AGENTS.md — SAFD Arson Investigations

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/safd-arson-investigations.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/fire-department-arson-investigations`
- **Key attribute columns:** `reporting_event_number`, `case_created_date`, `case_status_global`, `council_district`, `year`, `month`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Arson Arson Investigations Pulled all offenses that had an arson code name or were assigned to the arson unit Dropped duplicate offenses Group fire types Converted null, inaccurate, or out of state zip codes to 0


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "reporting_event_number", "case_created_date", "case_status_global", "council_district", "year", "month"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/safd-arson-investigations.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/safd-arson-investigations.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."council_district" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection safd-arson-investigations
uv run --python 3.13 tools/enrich_all.py --collections safd-arson-investigations
```
