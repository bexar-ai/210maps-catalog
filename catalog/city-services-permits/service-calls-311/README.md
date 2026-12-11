# 311 Service Calls

**[Open in data browser](https://210maps.com/#/city-services-permits/service-calls-311/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

311 Customer Service connects citizens with specially-trained customer service representatives ready to assist and facilitate City services including animals, potholes, solid waste collection, property maintenance, downed trees, etc. See more Online Service Requests at www.sanantonio.gov/311. NOTE: Data represents the past 365 days of the last upload date.

Published by San Antonio 311 Customer Service (311SA) logging non-emergency municipal service requests across Solid Waste, Animal Care, Public Works, Code Enforcement, and Parks. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/service-calls-311/service-calls-311.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `CASEID` | `integer` | The unique case reference number is assigned by the 311 Lagan customer relationship management system. |
| `OPENEDDATETIME` | `string` | The date and time that a case was submitted. |
| `SLA_Date` | `string` | Every service request type has a due date assigned to the request, based on the request type name. The SLA Date is the due date and time for the request type based on the service level agreement (SLA). Each service request type has a timeframe in which it is scheduled to be addressed. |
| `CLOSEDDATETIME` | `string` | The date and time that the case/request was was closed. If blank, the request has not been closed as of the Report Ending Date. |
| `Late (Yes/No)` | `string` | This indicates whether the case has surpassed its Service Level Agreement due date for the specific service request. |
| `Dept` | `string` | The City department to whom the case is assigned. |
| `REASONNAME` | `string` | The department division within the City deaprtment to whom the case is assigned. |
| `TYPENAME` | `string` | The service request type name for the issue being reported. Examples include stray animals, potholes, overgrown yards, junk vehicles, traffic signal malfunctions, etc. |
| `CASESTATUS` | `string` | The status of a case which is either open or closed. |
| `SOURCEID` | `string` | The source id is the method of input from which the case was received. |
| `OBJECTDESC` | `string` | The location address or intersection for the reported case/service requested. |
| `COUNCIL_DIST` | `integer` | Publisher field `COUNCIL_DIST` (`BIGINT`); no separate upstream field definition published. |
| `XCOORD` | `double` | The X coordinate of the case reported. |
| `YCOORD` | `double` | The Y coordinate of the case reported. |
| `Report Starting Date` | `string` | The start date range for the case open date for this extract file. |
| `Report Ending Date` | `string` | The end date range for the case open date for this extract file. |
| `CategoryKey` | `string` | Publisher field `CategoryKey` (`VARCHAR`); no separate upstream field definition published. |
| `Category` | `string` | This general category was developed to place 311 services in a high level category, different than their respective department. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Monitoring 311 resident service request volume, SLA response times, and category trends by department and City Council District.

## Application Limitations & Inappropriate Uses

- 311 call volume reflects resident reporting propensity as much as underlying physical need; do not interpret raw call counts as an unbiased census of municipal maintenance issues.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream `allservicecalls.csv` mixes `EPSG:2278` (Texas South Central feet, ~2.1e6 / 1.37e7) and `EPSG:4326` (WGS84 lon/lat, ~-98.5 / 29.4) in the same `XCOORD`/`YCOORD` columns; ingestion detects per-row coordinate system and normalizes all valid points into a single consistent CRS.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/service-calls](https://data.sanantonio.gov/dataset/service-calls)
- **Producer:** 311- City Services
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [311 Customer Service Department](https://www.sa.gov/Directory/Departments/311) — Official City of San Antonio 311 non-emergency service portal
- [311SA Online Service Request Portal](https://311.sanantonio.gov/) — Public 311SA web intake portal (redirects to Verint customer portal)
- [ICSO 311 Call Center Metrics Dashboard](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/311-Metrics) — Official 311 call center metrics dashboard maintained by ICSO
