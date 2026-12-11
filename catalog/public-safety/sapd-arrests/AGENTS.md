# AGENTS.md — SAPD Arrests

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-arrests/sapd-arrests.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/sapd-arrests/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/sapd-arrests`
- **Key attribute columns:** `Report_ID`, `Report_Date`, `Person`, `Offense`, `Severity`, `Service_Area`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Police Response Data Preparation - Arrests Arrest Reports • Filtered for SAPD jurisdiction only • Filtered out Cite & Release arrest type • Cleaned offense names to remove “|” character • Cleaned severity codes and replaced with descriptive words instead of abbreviation • Formatted report date column and created report month column • Zip codes are cleaned • Zip codes outside of jurisdiction are grouped into “Out of Jurisdiction” Additional steps done for all datasets in Power BI for text formatting. Integrated Community Safety


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Report_ID", "Report_Date", "Person", "Offense", "Severity", "Service_Area"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-arrests/sapd-arrests.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Top 15 ZIP codes by record volume
SELECT CAST("Zip_Code" AS VARCHAR) AS zip_code, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-arrests/sapd-arrests.parquet')
WHERE "Zip_Code" IS NOT NULL
GROUP BY 1
ORDER BY record_count DESC
LIMIT 15;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection sapd-arrests
uv run --python 3.13 tools/enrich_all.py --collections sapd-arrests
```
