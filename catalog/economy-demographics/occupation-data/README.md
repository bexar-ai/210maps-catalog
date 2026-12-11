# San Antonio Occupation Data

**[Open in data browser](https://210maps.com/#/economy-demographics/occupation-data/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Employment, hourly earnings, employment concentration in industry sectors by occupation.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/occupation-data/occupation-data.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/occupation-data/occupation-data.parquet');
```

### Category Breakdown by `Industry`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Industry
SELECT "Industry", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/occupation-data/occupation-data.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Industry` | `string` | Publisher field `Industry` (`VARCHAR`); no separate upstream field definition published. |
| `Occupation` | `string` | Publisher field `Occupation` (`VARCHAR`); no separate upstream field definition published. |
| `EmployedinIndustryGroup` | `double` | Publisher field `EmployedinIndustryGroup` (`DOUBLE`); no separate upstream field definition published. |
| `MedianHourlyEarnings` | `double` | Publisher field `MedianHourlyEarnings` (`DOUBLE`); no separate upstream field definition published. |
| `EmploymentConcentration` | `double` | Publisher field `EmploymentConcentration` (`DOUBLE`); no separate upstream field definition published. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/occupation-data](https://data.sanantonio.gov/dataset/occupation-data)
- **Producer:** City Government
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
