# Building Permits Issued

**[Open in data browser](https://210maps.com/#/city-services-permits/building-permits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The City requires permits for commercial and residential development, such as new single-family homes, commercial construction, remodels, additions and related activity like trade (mechanical, electrical, and plumbing) work. City review ensures that construction projects adhere to the City’s adopted Building Codes and the Unified Development Code to enhance the health and safety for you, your family and our community.

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/building-permits/building-permits.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `PERMIT TYPE` | `string` | The text description of the type of record. Note: Application and permit records in Hansen share the same description. For the Applications Submitted table, this is the name of the application record in Accela. For the Permits Issued table, this is the name of the permit record in Accela. |
| `PERMIT #` | `string` | The ID number assigned to either the application or the permit record in Accela. Note: In Hansen, applications and records share the unique ID number. Accela data includes combination permits that include more than one permit type in one ID. In these instances, the value in the "Permit #" column will be the same for multiple rows, but the value in the "Permit Type" column will reflect the type of permit that was issued for a particular project. |
| `PROJECT NAME` | `string` | Publisher field `PROJECT NAME` (`VARCHAR`); no separate upstream field definition published. |
| `WORK TYPE` | `string` | Whether the application or permit describes NEW or EXISTING construction. |
| `ADDRESS` | `string` | The project or site address (e.g. 1901 S Alamo St) |
| `LOCATION` | `double` | Any additional location information provided by applicant. |
| `X_COORD` | `double` | State Plane Coordinate System (SPCS83 Code TX-4204) northing |
| `Y_COORD` | `double` | State Plane Coordinate System (SPCS83 Code TX-4204) easting |
| `DATE SUBMITTED` | `string` | The date that the application was submitted |
| `DATE ISSUED` | `string` | The date that the permit was issued |
| `DECLARED VALUATION` | `double` | The project’s declared valuation |
| `AREA (SF)` | `double` | The project’s building area, in square feet |
| `PRIMARY CONTACT` | `string` | The primary contact on the application or permit record |
| `CD` | `string` | The council district where the project will take place (as applicable) |
| `NCD` | `string` | The Neighborhood Conservation District where the project will take place (as applicable) |
| `HD` | `string` | The Historic District where the project will take place (as applicable) |
| `_source_resource` | `string` | Name of the upstream CKAN resource file from which this row was ingested. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking residential and commercial construction activity, declared valuation, permit workflows, and zoning variance decisions across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding permit status or certificate of occupancy; confirm active permit conditions and inspections directly through BuildSA.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream Accela `permits_issued.csv` mixes `EPSG:2278` (feet) and `EPSG:4326` (lon/lat) inside the same `X_COORD`/`Y_COORD` columns; ingestion detects each row's coordinate system and normalizes all valid records into a single consistent CRS.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/building-permits](https://data.sanantonio.gov/dataset/building-permits)
- **Producer:** Land and Building Development
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Development Services Department (DSD)](https://www.sa.gov/Directory/Departments/DSD) — Permitting, plan review, inspections, zoning, and code compliance
- [DSD Constructing & Building Overview](https://www.sa.gov/Directory/Departments/DSD/Constructing) — Residential, commercial, and land development permitting guides
- [BuildSA Online Permitting Portal (Accela)](https://aca-prod.accela.com/COSA/Default.aspx) — Source Accela system backing Building Permits and Preliminary Plan Reviews datasets
