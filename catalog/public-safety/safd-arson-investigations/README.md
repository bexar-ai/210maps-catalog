# SAFD Arson Investigations

**[Open in data browser](https://210maps.com/#/public-safety/safd-arson-investigations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Fire arson report data.

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/safd-arson-investigations.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-arson-investigations/safd-arson-investigations.parquet');
```

### Attribute Join with City Council District Boundaries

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

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `reporting_event_number` | `string` | Publisher field `reporting_event_number` (`VARCHAR`); no separate upstream field definition published. |
| `case_created_date` | `datetime` | Publisher field `case_created_date` (`DATE`); no separate upstream field definition published. |
| `case_status_global` | `string` | Publisher field `case_status_global` (`VARCHAR`); no separate upstream field definition published. |
| `council_district` | `integer` | Publisher field `council_district` (`BIGINT`); no separate upstream field definition published. |
| `year` | `integer` | Publisher field `year` (`BIGINT`); no separate upstream field definition published. |
| `month` | `integer` | Publisher field `month` (`BIGINT`); no separate upstream field definition published. |
| `closed_status` | `string` | Publisher field `closed_status` (`VARCHAR`); no separate upstream field definition published. |
| `cleared` | `boolean` | Publisher field `cleared` (`BOOLEAN`); no separate upstream field definition published. |
| `yes_penal_code` | `boolean` | Publisher field `yes_penal_code` (`BOOLEAN`); no separate upstream field definition published. |
| `case_type` | `string` | Publisher field `case_type` (`VARCHAR`); no separate upstream field definition published. |
| `zip_code` | `integer` | Publisher field `zip_code` (`BIGINT`); no separate upstream field definition published. |

## Suggested Uses

- Analyzing SAFD emergency response volume, fire station coverage, inspection workload, and arson investigations by Council District or ZIP code.

## Application Limitations & Inappropriate Uses

- Do not treat static GIS response areas as real-time apparatus dispatch boundaries, and filter SAFD's `0` sentinel ZIP code before joining to Texas ZIP polygons.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Arson Arson Investigations Pulled all offenses that had an arson code name or were assigned to the arson unit Dropped duplicate offenses Group fire types Converted null, inaccurate, or out of state zip codes to 0

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/fire-department-arson-investigations](https://data.sanantonio.gov/dataset/fire-department-arson-investigations)
- **Producer:** Public  Safety
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Fire Department (SAFD)](https://www.sa.gov/Directory/Departments/SAFD) — Official SAFD homepage
