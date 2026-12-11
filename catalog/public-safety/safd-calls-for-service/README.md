# SAFD Calls for Service

**[Open in data browser](https://210maps.com/#/public-safety/safd-calls-for-service/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Fire calls for service within SAFD jurisdiction.

Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/safd-calls-for-service.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/safd-calls-for-service/safd-calls-for-service.parquet');
```

### Attribute Join with City Council District Boundaries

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

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `master_incident_number` | `string` | Publisher field `master_incident_number` (`VARCHAR`); no separate upstream field definition published. |
| `time_phonepickup` | `datetime` | Publisher field `time_phonepickup` (`TIMESTAMP`); no separate upstream field definition published. |
| `council_district` | `integer` | Publisher field `council_district` (`BIGINT`); no separate upstream field definition published. |
| `radio_type` | `string` | Publisher field `radio_type` (`VARCHAR`); no separate upstream field definition published. |
| `problem_dash` | `string` | Publisher field `problem_dash` (`VARCHAR`); no separate upstream field definition published. |
| `problem_subgroup_dash` | `string` | Publisher field `problem_subgroup_dash` (`VARCHAR`); no separate upstream field definition published. |
| `problem_group_dash` | `string` | Publisher field `problem_group_dash` (`VARCHAR`); no separate upstream field definition published. |
| `units_dispatched` | `double` | Publisher field `units_dispatched` (`DOUBLE`); no separate upstream field definition published. |
| `vehicle_dash` | `string` | Publisher field `vehicle_dash` (`VARCHAR`); no separate upstream field definition published. |
| `fire_or_ems` | `string` | Publisher field `fire_or_ems` (`VARCHAR`); no separate upstream field definition published. |
| `transported` | `integer` | Publisher field `transported` (`BIGINT`); no separate upstream field definition published. |
| `transport_incident` | `string` | Publisher field `transport_incident` (`VARCHAR`); no separate upstream field definition published. |
| `assist` | `string` | Publisher field `assist` (`VARCHAR`); no separate upstream field definition published. |
| `disp_group` | `string` | Publisher field `disp_group` (`VARCHAR`); no separate upstream field definition published. |
| `zip_code` | `integer` | Publisher field `zip_code` (`BIGINT`); no separate upstream field definition published. |
| `short_date` | `datetime` | Publisher field `short_date` (`DATE`); no separate upstream field definition published. |
| `week_day` | `string` | Publisher field `week_day` (`VARCHAR`); no separate upstream field definition published. |
| `hour` | `integer` | Publisher field `hour` (`BIGINT`); no separate upstream field definition published. |
| `year` | `integer` | Publisher field `year` (`BIGINT`); no separate upstream field definition published. |
| `month` | `integer` | Publisher field `month` (`BIGINT`); no separate upstream field definition published. |
| `seconds` | `double` | Publisher field `seconds` (`DOUBLE`); no separate upstream field definition published. |
| `cal_resp` | `boolean` | Publisher field `cal_resp` (`BOOLEAN`); no separate upstream field definition published. |

## Suggested Uses

- Analyzing SAFD emergency response volume, fire station coverage, inspection workload, and arson investigations by Council District or ZIP code.

## Application Limitations & Inappropriate Uses

- Do not treat static GIS response areas as real-time apparatus dispatch boundaries, and filter SAFD's `0` sentinel ZIP code before joining to Texas ZIP polygons.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Official City of San Antonio Data Preparation Guide excerpt: Public Safety Dashboard: Fire Response Data Preparation - Calls for Service Calls for Service (CFS) Filtered for SAFD only Pulled CFS based on phone pick up time Removed any test CFS Renamed problem types into non-technical terms Grouped problem types (Fire/Rescue, Medical, Other) Grouped vehicle types Grouped dispositions Converted null, inaccurate, or out of state zip codes to 0

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/fire-department-calls-for-service](https://data.sanantonio.gov/dataset/fire-department-calls-for-service)
- **Producer:** Public  Safety
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Fire Department (SAFD)](https://www.sa.gov/Directory/Departments/SAFD) — Official SAFD homepage
