# Household Income and Computer Access

**[Open in data browser](https://210maps.com/#/economy-demographics/income-computer-access/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

San Antonio and peer city income, poverty, and computer access data.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/income-computer-access/income-computer-access.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/income-computer-access/income-computer-access.parquet');
```

### Category Breakdown by `DataType`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by DataType
SELECT "DataType", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/income-computer-access/income-computer-access.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `DataType` | `string` | Publisher field `DataType` (`VARCHAR`); no separate upstream field definition published. |
| `City` | `string` | Publisher field `City` (`VARCHAR`); no separate upstream field definition published. |
| `Year` | `integer` | Publisher field `Year` (`BIGINT`); no separate upstream field definition published. |
| `Totalpopulation` | `double` | Publisher field `Totalpopulation` (`DOUBLE`); no separate upstream field definition published. |
| `Whitealoneorincombinationwithoneormoreotherraces` | `double` | Publisher field `Whitealoneorincombinationwithoneormoreotherraces` (`DOUBLE`); no separate upstream field definition published. |
| `BlackorAfricanAmericanaloneorincombinationwithoneormoreotherraces` | `double` | Publisher field `BlackorAfricanAmericanaloneorincombinationwithoneormoreotherraces` (`DOUBLE`); no separate upstream field definition published. |
| `AmericanIndianandAlaskaNativealoneorincombinationwithoneormoreotherraces` | `double` | Publisher field `AmericanIndianandAlaskaNativealoneorincombinationwithoneormoreotherraces` (`DOUBLE`); no separate upstream field definition published. |
| `Asianaloneorincombinationwithoneormoreotherraces` | `double` | Publisher field `Asianaloneorincombinationwithoneormoreotherraces` (`DOUBLE`); no separate upstream field definition published. |
| `SomeOtherRacealoneorincombinationwithoneormoreotherraces` | `double` | Publisher field `SomeOtherRacealoneorincombinationwithoneormoreotherraces` (`DOUBLE`); no separate upstream field definition published. |
| `HispanicorLatinoofanyrace` | `double` | Publisher field `HispanicorLatinoofanyrace` (`DOUBLE`); no separate upstream field definition published. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/income-computer-access](https://data.sanantonio.gov/dataset/income-computer-access)
- **Producer:** City Government
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
