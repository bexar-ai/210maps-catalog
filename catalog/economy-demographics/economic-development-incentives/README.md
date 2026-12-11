# Economic Development Incentives and Chapter 380 Programs

**[Open in data browser](https://210maps.com/#/economy-demographics/economic-development-incentives/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Active Incentive Agreements | Economic Development Department.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet');
```

### Category Breakdown by `Project Location`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Project Location
SELECT "Project Location", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/economic-development-incentives/economic-development-incentives.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Company Name` | `string` | Publisher field `Company Name` (`VARCHAR`); no separate upstream field definition published. |
| `Project Location` | `string` | Publisher field `Project Location` (`VARCHAR`); no separate upstream field definition published. |
| `Agreement Type` | `string` | Publisher field `Agreement Type` (`VARCHAR`); no separate upstream field definition published. |
| `Agreement URL` | `string` | Publisher field `Agreement URL` (`VARCHAR`); no separate upstream field definition published. |
| `Ordinance Date` | `datetime` | Publisher field `Ordinance Date` (`TIMESTAMP`); no separate upstream field definition published. |
| `Ordinance Number(s)` | `string` | Publisher field `Ordinance Number(s)` (`VARCHAR`); no separate upstream field definition published. |
| `Ordinance URL` | `string` | Publisher field `Ordinance URL` (`VARCHAR`); no separate upstream field definition published. |
| `Monitoring Start Date` | `datetime` | Publisher field `Monitoring Start Date` (`TIMESTAMP`); no separate upstream field definition published. |
| `Monitoring End Date` | `datetime` | Publisher field `Monitoring End Date` (`TIMESTAMP`); no separate upstream field definition published. |
| `Estimated Abatement Value` | `double` | Publisher field `Estimated Abatement Value` (`DOUBLE`); no separate upstream field definition published. |
| `Total Taxes Abated` | `double` | Publisher field `Total Taxes Abated` (`DOUBLE`); no separate upstream field definition published. |
| `Total Grants/Loans Awarded` | `string` | Publisher field `Total Grants/Loans Awarded` (`VARCHAR`); no separate upstream field definition published. |
| `Total Grants/Loans Disbursed` | `double` | Publisher field `Total Grants/Loans Disbursed` (`DOUBLE`); no separate upstream field definition published. |
| `Total Investment Required` | `double` | Publisher field `Total Investment Required` (`DOUBLE`); no separate upstream field definition published. |
| `Investment In Compliance` | `string` | Publisher field `Investment In Compliance` (`VARCHAR`); no separate upstream field definition published. |
| `Total Jobs Required` | `double` | Publisher field `Total Jobs Required` (`DOUBLE`); no separate upstream field definition published. |
| `Total Actual Jobs` | `string` | Publisher field `Total Actual Jobs` (`VARCHAR`); no separate upstream field definition published. |
| `Minimum Contract  Wage 1` | `double` | Publisher field `Minimum Contract  Wage 1` (`DOUBLE`); no separate upstream field definition published. |
| `70% Wage Requirement 2` | `double` | Publisher field `70% Wage Requirement 2` (`DOUBLE`); no separate upstream field definition published. |
| `Civic Engagement in Agreement` | `string` | Publisher field `Civic Engagement in Agreement` (`VARCHAR`); no separate upstream field definition published. |
| `_source_resource` | `string` | Name of the upstream CKAN resource file from which this row was ingested. |
| `City Grant Program Award` | `string` | Publisher field `City Grant Program Award` (`VARCHAR`); no separate upstream field definition published. |
| `Total Grant/Loans Disbursed` | `double` | Publisher field `Total Grant/Loans Disbursed` (`DOUBLE`); no separate upstream field definition published. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/economic-development-department-incentives-and-programs](https://data.sanantonio.gov/dataset/economic-development-department-incentives-and-programs)
- **Producer:** City Government
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
