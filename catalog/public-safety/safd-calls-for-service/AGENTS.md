# AGENTS.md — SAFD Calls for Service

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/safd-calls-for-service.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/fire-department-calls-for-service`
- **Key attribute columns:** `master_incident_number`, `time_phonepickup`, `council_district`, `radio_type`, `problem_dash`, `problem_subgroup_dash`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Calls for Service Calls for Service (CFS) Filtered for SAFD only Pulled CFS based on phone pick up time Removed any test CFS Renamed problem types into non-technical terms Grouped problem types (Fire/Rescue, Medical, Other) Grouped vehicle types Grouped dispositions Converted null, inaccurate, or out of state zip codes to 0


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "master_incident_number", "time_phonepickup", "council_district", "radio_type", "problem_dash", "problem_subgroup_dash"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/safd-calls-for-service.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/safd-calls-for-service.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."council_district" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection safd-calls-for-service
uv run --python 3.13 tools/enrich_all.py --collections safd-calls-for-service
```
