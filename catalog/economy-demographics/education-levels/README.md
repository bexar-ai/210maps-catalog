# Educational Attainment Levels

**[Open in data browser](https://210maps.com/#/economy-demographics/education-levels/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Education level data for San Antonio, US, Texas and peer cities.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/education-levels/education-levels.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/education-levels/education-levels.parquet');
```

### Category Breakdown by `Year`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Year
SELECT "Year", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/education-levels/education-levels.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Year` | `integer` | Publisher field `Year` (`BIGINT`); no separate upstream field definition published. |
| `GeographicAreaNameCity` | `string` | Publisher field `GeographicAreaNameCity` (`VARCHAR`); no separate upstream field definition published. |
| `HighschoolorLess` | `double` | Publisher field `HighschoolorLess` (`DOUBLE`); no separate upstream field definition published. |
| `Lessthan9thgrade` | `double` | Publisher field `Lessthan9thgrade` (`DOUBLE`); no separate upstream field definition published. |
| `Ninthto12thgradenodiploma` | `double` | Publisher field `Ninthto12thgradenodiploma` (`DOUBLE`); no separate upstream field definition published. |
| `Highschoolgraduateincludesequivalency` | `double` | Publisher field `Highschoolgraduateincludesequivalency` (`DOUBLE`); no separate upstream field definition published. |
| `SomeCollegeorAssociatesDegree` | `double` | Publisher field `SomeCollegeorAssociatesDegree` (`DOUBLE`); no separate upstream field definition published. |
| `Somecollegenodegree` | `double` | Publisher field `Somecollegenodegree` (`DOUBLE`); no separate upstream field definition published. |
| `Associatesdegree` | `double` | Publisher field `Associatesdegree` (`DOUBLE`); no separate upstream field definition published. |
| `Bachelorsdegree` | `double` | Publisher field `Bachelorsdegree` (`DOUBLE`); no separate upstream field definition published. |
| `Graduateorprofessionaldegree` | `double` | Publisher field `Graduateorprofessionaldegree` (`DOUBLE`); no separate upstream field definition published. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/education-levels](https://data.sanantonio.gov/dataset/education-levels)
- **Producer:** City Government
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
