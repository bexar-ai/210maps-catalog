# SAFD Fire Inspections

**[Open in data browser](https://210maps.com/#/public-safety/safd-inspections/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Fire inspection report data.

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/safd-inspections.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-inspections/safd-inspections.parquet');
```

### Geographic Aggregation by ZIP Code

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

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `inspection_sequence_number` | `integer` | Publisher field `inspection_sequence_number` (`BIGINT`); no separate upstream field definition published. |
| `inspection_date` | `datetime` | Publisher field `inspection_date` (`DATE`); no separate upstream field definition published. |
| `result` | `string` | Publisher field `result` (`VARCHAR`); no separate upstream field definition published. |
| `year` | `integer` | Publisher field `year` (`BIGINT`); no separate upstream field definition published. |
| `month` | `integer` | Publisher field `month` (`BIGINT`); no separate upstream field definition published. |
| `zip_code` | `integer` | Publisher field `zip_code` (`BIGINT`); no separate upstream field definition published. |
| `inspection_group` | `string` | Publisher field `inspection_group` (`VARCHAR`); no separate upstream field definition published. |

## Suggested Uses

- Analyzing SAFD emergency response volume, fire station coverage, inspection workload, and arson investigations by Council District or ZIP code.

## Application Limitations & Inappropriate Uses

- Do not treat static GIS response areas as real-time apparatus dispatch boundaries, and filter SAFD's `0` sentinel ZIP code before joining to Texas ZIP polygons.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Inspections Fire Inspections Pulled all completed COSA inspections related to fire Converted null, inaccurate, or out of state zip codes to 0

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/fire-department-inspections](https://data.sanantonio.gov/dataset/fire-department-inspections)
- **Producer:** Public  Safety
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Fire Department (SAFD)](https://www.sa.gov/Directory/Departments/SAFD) — Official SAFD homepage
