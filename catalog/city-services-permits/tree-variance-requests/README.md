# Tree Variance Requests

**[Open in data browser](https://210maps.com/#/city-services-permits/tree-variance-requests/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Variances are not waivers or exceptions. They are specifically listed in the code and are alternative ways to meet intent of the code when hardships exist. Staff and developers coordinate daily to comply with the code (preliminary meetings, technical reviews, staff review of potential variance requests by applicant).

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet');
```

### Attribute Join with City Council District Boundaries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tree-variance-requests/tree-variance-requests.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."Council District/ETJ" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Reporting Period` | `string` | Publisher field `Reporting Period` (`VARCHAR`); no separate upstream field definition published. |
| `TPV #` | `string` | Publisher field `TPV #` (`VARCHAR`); no separate upstream field definition published. |
| `Variance Type` | `string` | Publisher field `Variance Type` (`VARCHAR`); no separate upstream field definition published. |
| `Plat/AP#` | `string` | Publisher field `Plat/AP#` (`VARCHAR`); no separate upstream field definition published. |
| `Council District/ETJ` | `string` | Publisher field `Council District/ETJ` (`VARCHAR`); no separate upstream field definition published. |
| `Location` | `string` | Publisher field `Location` (`VARCHAR`); no separate upstream field definition published. |
| `Date Submitted` | `datetime` | Publisher field `Date Submitted` (`DATE`); no separate upstream field definition published. |
| `Decision Date` | `string` | Publisher field `Decision Date` (`VARCHAR`); no separate upstream field definition published. |
| `Decision Outcome` | `string` | Publisher field `Decision Outcome` (`VARCHAR`); no separate upstream field definition published. |
| `Owner` | `string` | Publisher field `Owner` (`VARCHAR`); no separate upstream field definition published. |
| `Land Use` | `string` | Publisher field `Land Use` (`VARCHAR`); no separate upstream field definition published. |
| `Hardship` | `string` | Publisher field `Hardship` (`VARCHAR`); no separate upstream field definition published. |
| `Project Acreage` | `string` | Publisher field `Project Acreage` (`VARCHAR`); no separate upstream field definition published. |
| `Impacted Tree Category` | `string` | Publisher field `Impacted Tree Category` (`VARCHAR`); no separate upstream field definition published. |
| `Dollars Into Fund` | `string` | Publisher field `Dollars Into Fund` (`VARCHAR`); no separate upstream field definition published. |
| `Applicant Mitigated above Code` | `string` | Publisher field `Applicant Mitigated above Code` (`VARCHAR`); no separate upstream field definition published. |
| `Staff Comments` | `string` | Publisher field `Staff Comments` (`VARCHAR`); no separate upstream field definition published. |

## Suggested Uses

- Tracking residential and commercial construction activity, declared valuation, permit workflows, and zoning variance decisions across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding permit status or certificate of occupancy; confirm active permit conditions and inspections directly through BuildSA.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/variance-requests](https://data.sanantonio.gov/dataset/variance-requests)
- **Producer:** Land and Building Development
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Development Services Department (DSD)](https://www.sa.gov/Directory/Departments/DSD) — Permitting, plan review, inspections, zoning, and code compliance
- [DSD Constructing & Building Overview](https://www.sa.gov/Directory/Departments/DSD/Constructing) — Residential, commercial, and land development permitting guides
- [BuildSA Online Permitting Portal (Accela)](https://aca-prod.accela.com/COSA/Default.aspx) — Source Accela system backing Building Permits and Preliminary Plan Reviews datasets
