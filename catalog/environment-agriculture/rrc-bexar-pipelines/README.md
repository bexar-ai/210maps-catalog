# Texas RRC Regulated Oil & Gas Pipelines (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/rrc-bexar-pipelines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

354 Railroad Commission of Texas (RRC) regulated transmission and gathering pipeline segments intersecting Bexar County (665.1 total mapped miles), carrying natural gas, refined liquid products, crude oil, and HVLs with operator names, T-4 permits, diameters, and interstate status.

Includes major transmission corridors supplying San Antonio power plants, refineries, and terminals across Bexar County, filtered spatially against the Bexar County boundary so cross-county segments are preserved.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/rrc-bexar-pipelines.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT COMMODITY_DESCRIPTION, STATUS, count(*) AS segments,
       round(sum(segment_miles), 1) AS total_miles,
       round(avg(DIAMETER), 1) AS avg_diameter_in
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/rrc-bexar-pipelines/rrc-bexar-pipelines.parquet')
GROUP BY 1, 2
ORDER BY total_miles DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | Upstream ArcGIS feature identifier. |
| `OPERATOR` | `string` | Pipeline operating company name registered with RRC. |
| `P5_NUM` | `string` | RRC Organization Report (Form P-5) operator ID. |
| `COMMODITY_DESCRIPTION` | `string` | Transported hydrocarbon or fluid commodity description (e.g., `NATURAL GAS`, `REFINED LIQUID PRODUCT`). |
| `COMMODITY` | `string` | Commodity classification code/label. |
| `SYSTEM_NAME` | `string` | Operator pipeline system name. |
| `SUBSYSTEM_NAME` | `string` | Pipeline subsystem or lateral name. |
| `SYSTEM_TYPE` | `string` | Transmission, gathering, or distribution system class. |
| `DIAMETER` | `double` | Nominal outside pipe diameter in inches. |
| `T4PERMIT` | `string` | Texas RRC Form T-4 pipeline permit number. |
| `T4PERMIT_MILES` | `double` | Permitted line mileage reported on the T-4 filing. |
| `INTERSTATE` | `string` | Whether the segment is federally regulated as an interstate pipeline (`Yes`/`No`). |
| `STATUS` | `string` | Operational status (`In Service`, `Idle`, `Abandoned`, etc.). |
| `COUNTY_FIPS` | `string` | 3-digit Texas county FIPS code (`029` for Bexar; border-crossing segments may carry adjacent county FIPS). |
| `COUNTY_NAME` | `string` | Upstream county name attribute. |
| `segment_miles` | `double` | Mapped polyline length in miles computed in `EPSG:2278`. |
| `geometry` | `string` | Feature geometry (LineString) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Land-use planning, right-of-way screening, and emergency response awareness for high-pressure natural gas and refined product transmission corridors.
- Analyzing pipeline operator networks (`OPERATOR`, `T4PERMIT`) and diameter distributions across Bexar County.
- Evaluating pipeline crossings over the Edwards Aquifer Recharge Zone (`edwards-aquifer-zones`) and major creeks.

## Application Limitations & Inappropriate Uses

- NEVER use GIS pipeline maps for excavation clearance or dig-site safety! Texas RRC public GIS lines are generalized to approximately ±500 feet for security and scale — always call **811 (Texas811)** before digging.
- Operator contact phone numbers (`CONTACT_PHONE_NUMBER`) were intentionally stripped during ingestion.

## Known Biases, Caveats & Data Preparation

- Spatially filtered to pipeline segments intersecting the official Bexar County boundary (capturing both `COUNTY_FIPS = '029'` and boundary-crossing interstate lines).
- Small local utility distribution mains (e.g., CPS Energy neighborhood gas distribution pipes) are generally excluded from RRC's T-4 transmission/gathering layer.

## Official References & Provenance

- **Authoritative upstream source:** [Texas RRC Public GIS Viewer MapServer Layer 12 (QPipelines)](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/12)
- **Producer:** [Railroad Commission of Texas (RRC)](https://www.rrc.texas.gov/pipeline-safety/)
- **License:** `other` ([Railroad Commission of Texas Public GIS Open Data](https://www.rrc.texas.gov/about-us/organization-activities/open-records/))
- [Texas811 — Call Before You Dig](https://www.texas811.org/) — Mandatory free underground utility and pipeline locating service
- [RRC Pipeline Safety & Public GIS](https://www.rrc.texas.gov/pipeline-safety/) — Official Railroad Commission of Texas pipeline oversight
