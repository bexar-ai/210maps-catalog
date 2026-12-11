# Board of Adjustment Cases

**[Open in data browser](https://210maps.com/#/city-services-permits/board-of-adjustments/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The Board of Adjustment (BOA) holds quasi-judicial public hearings to determine requests made by property owners in the City of San Antonio for special exceptions, variances and appeals of administrative interpretations or decisions, as authorized by state law and local ordinance.

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet');
```

### Attribute Join with City Council District Boundaries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/board-of-adjustments/board-of-adjustments.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."City Council District" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Case Number` | `string` | Publisher field `Case Number` (`VARCHAR`); no separate upstream field definition published. |
| `Applicant` | `string` | Publisher field `Applicant` (`VARCHAR`); no separate upstream field definition published. |
| `Owner` | `string` | Publisher field `Owner` (`VARCHAR`); no separate upstream field definition published. |
| `Site Address` | `string` | Publisher field `Site Address` (`VARCHAR`); no separate upstream field definition published. |
| `Application Request` | `string` | Publisher field `Application Request` (`VARCHAR`); no separate upstream field definition published. |
| `Request Type` | `string` | Publisher field `Request Type` (`VARCHAR`); no separate upstream field definition published. |
| `Date Submitted` | `datetime` | Publisher field `Date Submitted` (`DATE`); no separate upstream field definition published. |
| `BOA Meeting Date` | `string` | Publisher field `BOA Meeting Date` (`VARCHAR`); no separate upstream field definition published. |
| `Request Status` | `string` | Publisher field `Request Status` (`VARCHAR`); no separate upstream field definition published. |
| `City Council District` | `string` | Publisher field `City Council District` (`VARCHAR`); no separate upstream field definition published. |
| `Historic District` | `string` | Publisher field `Historic District` (`VARCHAR`); no separate upstream field definition published. |
| `Neighborhood Association` | `string` | Publisher field `Neighborhood Association` (`VARCHAR`); no separate upstream field definition published. |

## Suggested Uses

- Tracking residential and commercial construction activity, declared valuation, permit workflows, and zoning variance decisions across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding permit status or certificate of occupancy; confirm active permit conditions and inspections directly through BuildSA.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/board-of-adjustments](https://data.sanantonio.gov/dataset/board-of-adjustments)
- **Producer:** Land and Building Development
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Development Services Department (DSD)](https://www.sa.gov/Directory/Departments/DSD) — Permitting, plan review, inspections, zoning, and code compliance
- [DSD Constructing & Building Overview](https://www.sa.gov/Directory/Departments/DSD/Constructing) — Residential, commercial, and land development permitting guides
- [BuildSA Online Permitting Portal (Accela)](https://aca-prod.accela.com/COSA/Default.aspx) — Source Accela system backing Building Permits and Preliminary Plan Reviews datasets
