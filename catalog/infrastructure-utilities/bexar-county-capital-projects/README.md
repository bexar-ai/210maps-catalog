# Bexar County Public Works Capital Improvement Projects (Flood & Road CIPs)

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/bexar-county-capital-projects/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Active and completed Bexar County Public Works capital improvement project corridors covering flood-control low-water crossing (LWC) removals, drainage improvements, roadway expansions, road reconstructions, and new signalized intersections across all four Bexar County Commissioner Precincts.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/bexar-county-capital-projects/bexar-county-capital-projects.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `Project_ID` | `string` | Bexar County Public Works capital project identifier. |
| `Location_Description` | `string` | Location Description (upstream field `Location_Description`). |
| `Precinct` | `string` | Bexar County Commissioner Precinct number. |
| `From_Limit` | `string` | From Limit (upstream field `From_Limit`). |
| `To_Limit` | `string` | To Limit (upstream field `To_Limit`). |
| `Jurisdiction` | `string` | Upstream field `Jurisdiction` (`VARCHAR`); no separate upstream field definition published. |
| `Project_Name` | `string` | Public name of the road, bridge, intersection, or flood-control capital project. |
| `Project_Phase` | `string` | Project Phase (upstream field `Project_Phase`). |
| `Funding_Type_1` | `string` | Funding Type 1 (upstream field `Funding_Type_1`). |
| `Funding_Type_2` | `string` | Funding Type 2 (upstream field `Funding_Type_2`). |
| `Funding_Type_3` | `string` | Funding Type 3 (upstream field `Funding_Type_3`). |
| `Work_Type` | `string` | Detailed capital improvement work classification. |
| `Scope` | `string` | Upstream field `Scope` (`VARCHAR`); no separate upstream field definition published. |
| `Project_Status` | `string` | Current lifecycle status (e.g., `Design`, `Bid Phase`, `Construction`, `Completed`). |
| `Project_Status_Notes` | `string` | Project Status Notes (upstream field `Project_Status_Notes`). |
| `Project_Progress` | `double` | Project Progress (upstream field `Project_Progress`). |
| `Project_Notes` | `string` | Project Notes (upstream field `Project_Notes`). |
| `Consultant` | `string` | Upstream field `Consultant` (`VARCHAR`); no separate upstream field definition published. |
| `Design_Status` | `string` | Design Status (upstream field `Design_Status`). |
| `Design_Progress` | `integer` | Design Progress (upstream field `Design_Progress`). |
| `Advertise_Date` | `string` | Advertise Date (upstream field `Advertise_Date`). |
| `Bid_Date` | `string` | Bid Date (upstream field `Bid_Date`). |
| `Joint_Bid` | `string` | Joint Bid (upstream field `Joint_Bid`). |
| `Contractor` | `string` | Upstream field `Contractor` (`VARCHAR`); no separate upstream field definition published. |
| `Construction_Cost` | `double` | Estimated or contracted construction cost in USD. |
| `Const_Cost_Notes` | `string` | Construction Cost Notes (upstream field `Const_Cost_Notes`). |
| `Construction_Start` | `string` | Construction Start (upstream field `Construction_Start`). |
| `Construction_End` | `string` | Construction End (upstream field `Construction_End`). |
| `Construction_Status` | `string` | Construction Status (upstream field `Construction_Status`). |
| `Construction_Progress` | `integer` | Construction Progress (upstream field `Construction_Progress`). |
| `Warranty_Start` | `string` | Warranty Start (upstream field `Warranty_Start`). |
| `Warranty_End` | `string` | Warranty End (upstream field `Warranty_End`). |
| `Shape.STLength()` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `project_category` | `string` | Derived high-level capital project category (`Flood Control & Drainage`, `Roadway & Bridge`, `Intersection & Signal`, `Other Capital Project`). |
| `geometry` | `string` | Feature geometry (LINESTRING) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking county flood-control and roadway construction progress, funding sources, and project budgets across unincorporated Bexar County and partner municipalities.
- Comparing county flood-control CIPs against FEMA floodplains, HALT low-water flood sensors, and AAMPO regional TIP projects.

## Application Limitations & Inappropriate Uses

- Project schedules, status notes, and construction cost estimates reflect Bexar County Public Works' live GIS snapshot and are subject to change during design and bidding.
- Staff project manager names, emails, and phone numbers present upstream are intentionally removed for privacy.

## Known Biases, Caveats & Data Preparation

- Mirrored from `maps.bexar.org/arcgis/rest/services/PW/Capital_Projects/MapServer/0` in native `EPSG:2278`.
- Personal staff contact columns (`Primary_Project_Manager`, `Primary_Proj_Mgr_Email`, `Primary_Proj_Mgr_Phone`, `Secondary_Project_Manager`, `Secondary_Proj_Mgr_Email`, `Secondary_Proj_Mgr_Phone`) are stripped during ingestion; epoch dates are converted to `YYYY-MM-DD`.

## Official References & Provenance

- **Authoritative source page:** [https://www.bexar.org/1713/Public-Works](https://www.bexar.org/1713/Public-Works)
- **Producer:** [Bexar County Public Works](https://www.bexar.org/1713/Public-Works)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
