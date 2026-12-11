# Preliminary Plan Review Meetings

**[Open in data browser](https://210maps.com/#/city-services-permits/preliminary-plan-reviews/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Preliminary Development Plan Review (PDPR) and Preliminary Plan Review (PPR) meetings offer opportunities for the owner and/or owner’s agent(s) to meet with Development Services staff to discuss future development projects. These meetings will assist the owner and/or design team to identify items that need to be addressed or modified before the development plans are submitted to the City for review.

Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/preliminary-plan-reviews/preliminary-plan-reviews.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Record ID` | `string` | The identification number used to reference a record in Accela |
| `Application Type` | `string` | The type of application which initiated the record in Accela. In this case, either a "Preliminary Plan Review - Building" or "Preliminary Plan Review - Land Development". |
| `Application Name` | `string` | The name given to the application in which to reference it by. |
| `Project Name` | `string` | The name of the building preliminary plan review project that is the subject of the preliminary plan review. |
| `Received Date` | `string` | The date on which the application was received into Accela. |
| `Type of Review` | `string` | Only in instances of applications of the type "Preliminary Plan Review - Building", this field indicates the type of building plan review to occur. |
| `Project Description` | `string` | A short description of the project the preliminary plan review application is being submitted for. |
| `Other Description` | `string` | Only in instances of applications of the type "Preliminary Plan Review - Building", this is an additional field for notes pertaining to the application/project. |
| `Street #` | `double` | The street number of the project address. |
| `Pre Direction` | `string` | The pre direction of the project address (i.e. "N" for North). |
| `Street Name` | `string` | The street name of the project address. |
| `Street Type` | `string` | The street type of the project address (i.e. "ST" for Street, or "BLVD" for Boulevard. |
| `Post Direction` | `string` | The post direction of the project address (i.e. "N" for North). |
| `Unit/Suite` | `double` | The unit or suite of the project address (i.e. "1408"). |
| `Level` | `double` | The level of the project address (i.e. "2"). |
| `Building` | `string` | The building number of the project address (i.e. "Building 2"). |
| `City` | `string` | The city of the project address (i.e. "San Antonio"). |
| `State` | `string` | The state of the project address (i.e. "Texas"). |
| `Zip Code` | `double` | The zip code of the project address (i.e. "78201"). |
| `X-Coordinate` | `double` | The X-coordinate of the project (i.e. "2123231.5"). |
| `Y-Coordinate` | `double` | The Y-coordinate of the project ("13670197.3"). |
| `Parcel(s)` | `string` | Publisher field `Parcel(s)` (`VARCHAR`); no separate upstream field definition published. |
| `Council District(s)` | `string` | The council district where the project address resides. |
| `Neighborhood Association(s)` | `string` | The neighborhood association in which the project address will reside. |
| `School District(s)` | `string` | The school districts in which the project address will reside. |
| `Master Development Plan(s)` | `string` | Only in instances of applications of the type "Preliminary Plan Review - Building", the name of Master Development Plan the project would be apart of. |
| `San Antonio City Limits` | `string` | If the address falls within the city limits then "San Antonio City Limits" is entered in the field. If not, the field will contain "NULL". |
| `Owner Name` | `string` | The Name of the owner of project if given at time of application submittal, otherwise "NULL". |
| `Number of Stories` | `double` | Only in instances of applications of the type "Preliminary Plan Review - Building", the number of stories of the proposed building or structure. |
| `Land Sq Ft` | `string` | The square footage of the land of the property the project would be built on. |
| `Project Square Footage` | `double` | Only in instances of applications of the type "Preliminary Plan Review - Building", the square footage of the proposed project building or structure. |
| `Scheduled Meeting Date` | `string` | The proposed scheduled meeting date (which may not be the actual meeting date as it can change to meet customer and department needs) |
| `Estimated Start Date` | `string` | The estimated start date of the proposed project. |
| `Estimated Construction Cost` | `double` | Publisher field `Estimated Construction Cost` (`DOUBLE`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking residential and commercial construction activity, declared valuation, permit workflows, and zoning variance decisions across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding permit status or certificate of occupancy; confirm active permit conditions and inspections directly through BuildSA.

## Known Biases, Caveats & Data Preparation

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream `accelalanddevplanrevextract.csv` stores `EPSG:4326` (WGS84 lon/lat) values inside `X-Coordinate`/`Y-Coordinate` alongside `Lat`/`Long`; ingestion detects per-row CRS automatically.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/preliminary-plan-reviews](https://data.sanantonio.gov/dataset/preliminary-plan-reviews)
- **Producer:** Land and Building Development
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Development Services Department (DSD)](https://www.sa.gov/Directory/Departments/DSD) — Permitting, plan review, inspections, zoning, and code compliance
- [DSD Constructing & Building Overview](https://www.sa.gov/Directory/Departments/DSD/Constructing) — Residential, commercial, and land development permitting guides
- [BuildSA Online Permitting Portal (Accela)](https://aca-prod.accela.com/COSA/Default.aspx) — Source Accela system backing Building Permits and Preliminary Plan Reviews datasets
