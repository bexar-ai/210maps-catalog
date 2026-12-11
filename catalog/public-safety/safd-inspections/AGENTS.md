# AGENTS.md — SAFD Fire Inspections

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/safd-inspections.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/fire-department-inspections`
- **Key attribute columns:** `inspection_sequence_number`, `inspection_date`, `result`, `year`, `month`, `zip_code`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Inspections Fire Inspections Pulled all completed COSA inspections related to fire Converted null, inaccurate, or out of state zip codes to 0


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "inspection_sequence_number", "inspection_date", "result", "year", "month", "zip_code"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/safd-inspections.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top 15 ZIP codes by record volume
SELECT CAST("zip_code" AS VARCHAR) AS zip_code, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/safd-inspections.parquet')
WHERE "zip_code" IS NOT NULL
GROUP BY 1
ORDER BY record_count DESC
LIMIT 15;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection safd-inspections
uv run --python 3.13 tools/enrich_all.py --collections safd-inspections
```
