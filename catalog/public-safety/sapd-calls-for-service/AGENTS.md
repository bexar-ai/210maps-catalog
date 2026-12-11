# AGENTS.md — SAPD Calls for Service

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-for-service/sapd-calls-for-service.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-for-service/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/sapd-calls-for-service`
- **Key attribute columns:** `Master_Incident_Number`, `Response_Date`, `Priority`, `Problem`, `Service_Area`, `Type`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Police Response Data Preparation – Calls for Service Calls for Service (CFS) • Filtered for SAPD jurisdiction only • Priority numbers are grouped into Emergency and Non-Emergency categories • Dispositions are grouped • Disposition types (Cleared, NOR, Cancelled) are created • Duplicate master incidents numbers are dropped • Records without master incident numbers are dropped • Records with blank Problem are dropped • Special characters like “^” or “z-” are removed from problem types • Zip codes are cleaned • Zip codes outside of jurisdiction are grouped into “Out of Jurisdiction” Additional steps done for all datasets in Power BI for text formatting. Integrated Community Safety


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Master_Incident_Number", "Response_Date", "Priority", "Problem", "Service_Area", "Type"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-for-service/sapd-calls-for-service.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top 15 ZIP codes by record volume
SELECT CAST("Postal_Code" AS VARCHAR) AS zip_code, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-calls-for-service/sapd-calls-for-service.parquet')
WHERE "Postal_Code" IS NOT NULL
GROUP BY 1
ORDER BY record_count DESC
LIMIT 15;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection sapd-calls-for-service
uv run --python 3.13 tools/enrich_all.py --collections sapd-calls-for-service
```
