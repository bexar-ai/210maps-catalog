# AGENTS.md — SAPD Reported Offenses

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/sapd-offenses.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/sapd-offenses`
- **Key attribute columns:** `Report_ID`, `Report_Date`, `NIBRS_Code_Name`, `NIBRS_Crime_Against`, `Service_Area`, `NIBRS_Group`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Police Response Data Preparation - Offenses Offense Reports • Filtered for SAPD jurisdiction only • Filtered out “Not Reportable to NIBRS” • Filtered for NIBRS Group A only • Grouped NIBRS codes and replaced with descriptive words instead of letter/number designation • Cleaned offense names to remove “|” character • Zip codes are cleaned • Zip codes outside of jurisdiction are grouped into “Out of Jurisdiction” Additional steps done for all datasets in Power BI for text formatting. Integrated Community Safety


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Report_ID", "Report_Date", "NIBRS_Code_Name", "NIBRS_Crime_Against", "Service_Area", "NIBRS_Group"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/sapd-offenses.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top 15 ZIP codes by record volume
SELECT CAST("Zip_Code" AS VARCHAR) AS zip_code, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/sapd-offenses.parquet')
WHERE "Zip_Code" IS NOT NULL
GROUP BY 1
ORDER BY record_count DESC
LIMIT 15;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection sapd-offenses
uv run --python 3.13 tools/enrich_all.py --collections sapd-offenses
```
