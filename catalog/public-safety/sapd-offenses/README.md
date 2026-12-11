# SAPD Reported Offenses

**[Open in data browser](https://210maps.com/#/public-safety/sapd-offenses/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Police offense reports data.

Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/sapd-offenses.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/sapd-offenses/sapd-offenses.parquet');
```

### Geographic Aggregation by ZIP Code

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

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Report_ID` | `integer` | Publisher field `Report_ID` (`BIGINT`); no separate upstream field definition published. |
| `Report_Date` | `datetime` | Publisher field `Report_Date` (`DATE`); no separate upstream field definition published. |
| `NIBRS_Code_Name` | `string` | Publisher field `NIBRS_Code_Name` (`VARCHAR`); no separate upstream field definition published. |
| `NIBRS_Crime_Against` | `string` | Publisher field `NIBRS_Crime_Against` (`VARCHAR`); no separate upstream field definition published. |
| `Service_Area` | `string` | Publisher field `Service_Area` (`VARCHAR`); no separate upstream field definition published. |
| `NIBRS_Group` | `string` | Publisher field `NIBRS_Group` (`VARCHAR`); no separate upstream field definition published. |
| `Zip_Code` | `string` | Publisher field `Zip_Code` (`VARCHAR`); no separate upstream field definition published. |
| `DateTime` | `datetime` | Publisher field `DateTime` (`DATE`); no separate upstream field definition published. |

## Suggested Uses

- Analyzing SAPD patrol districts, service areas, dispatch call volume, reported NIBRS Group A offenses, and arrest trends by ZIP code or patrol zone.

## Application Limitations & Inappropriate Uses

- Do not infer exact street-level crime locations from ZIP-level tables, and do not equate reported NIBRS Group A offenses or calls for service with total underlying victimization.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Police Response Data Preparation - Offenses Offense Reports • Filtered for SAPD jurisdiction only • Filtered out “Not Reportable to NIBRS” • Filtered for NIBRS Group A only • Grouped NIBRS codes and replaced with descriptive words instead of letter/number designation • Cleaned offense names to remove “|” character • Zip codes are cleaned • Zip codes outside of jurisdiction are grouped into “Out of Jurisdiction” Additional steps done for all datasets in Power BI for text formatting. Integrated Community Safety

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/sapd-offenses](https://data.sanantonio.gov/dataset/sapd-offenses)
- **Producer:** Public  Safety
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Police Department (SAPD)](https://www.sa.gov/Directory/Departments/SAPD) — Official SAPD homepage
