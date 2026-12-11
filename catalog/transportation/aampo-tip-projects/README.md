# AAMPO Transportation Improvement Program (TIP 2027–2030) & MTP Projects

**[Open in data browser](https://210maps.com/#/transportation/aampo-tip-projects/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Planned short-range Transportation Improvement Program (TIP 2027–2030) and long-range Mobility 2050 Metropolitan Transportation Plan (MTP) roadway, transit, operational, and active-transportation projects across the Alamo Area MPO region. Each corridor segment includes TxDOT CSJ numbers, sponsoring agency (`SUBAGENCY`), work type, let date, funding category, and estimated total project cost.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-tip-projects/aampo-tip-projects.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `MPO_NUM` | `string` | Upstream field `MPO_NUM` (`VARCHAR`); no separate upstream field definition published. |
| `TOTAL_PROJECT` | `integer` | Total Project Cost (upstream field `TOTAL_PROJECT`). |
| `FisYear` | `double` | Fiscal Year (upstream field `FisYear`). |
| `YEAR` | `string` | Fiscal Year (upstream field `YEAR`). |
| `TYPE_OF_WORK` | `string` | Type of Work (upstream field `TYPE_OF_WORK`). |
| `MPO_Number` | `double` | MPO Number (upstream field `MPO_Number`). |
| `MPO_NUM_Txt` | `string` | MPO Number txt (upstream field `MPO_NUM_Txt`). |
| `TYPE_OF_WORK_NEW` | `string` | Type of Project (upstream field `TYPE_OF_WORK_NEW`). |
| `Plan_Type` | `string` | Coded values (6): `TIP`=TIP, `MTP`=MTP, `LET`=LET, `CANCELLED`=Cancelled, `TRANSFERRED`=Transferred (+1 more). |
| `CSJ` | `string` | Upstream field `CSJ` (`VARCHAR`); no separate upstream field definition published. |
| `LET_DATE` | `string` | Let Date (upstream field `LET_DATE`). |
| `TIP_FY` | `string` | Coded values (3): `FY_2023_2026`=TIP FY 2023-2026, `FY_2025_2028`=TIP FY 2025-2028, `FY_2027_2030`=TIP FY 2027-2030. |
| `SUBAGENCY` | `string` | Responsible Agency (upstream field `SUBAGENCY`). |
| `LIMIT_TO` | `string` | Limit to (upstream field `LIMIT_TO`). |
| `LIMIT_FROM` | `string` | Limit from (upstream field `LIMIT_FROM`). |
| `NAME` | `string` | Project Name (upstream field `NAME`). |
| `PROJECT_HI` | `string` | Project History (upstream field `PROJECT_HI`). |
| `DESCRIPTION` | `string` | Project Description (upstream field `DESCRIPTION`). |
| `COUNTY` | `string` | Upstream field `COUNTY` (`VARCHAR`); no separate upstream field definition published. |
| `TIP` | `string` | Coded values (1): `TIP`=TIP. |
| `MTP` | `string` | Coded values (1): `MTP`=MTP. |
| `NETWORK_YEARS` | `string` | Network Years (upstream field `NETWORK_YEARS`). |
| `Network_Yr` | `string` | Network Year (upstream field `Network_Yr`). |
| `PHASE` | `string` | Upstream field `PHASE` (`VARCHAR`); no separate upstream field definition published. |
| `UTP` | `string` | Coded values (1): `UTP`=UTP. |
| `UTP_27` | `string` | Upstream field `UTP_27` (`VARCHAR`); no separate upstream field definition published. |
| `UTP_Priority` | `double` | UTP Priority (upstream field `UTP_Priority`). |
| `AWARD_DATE` | `string` | Award Date (upstream field `AWARD_DATE`). |
| `Mappable` | `string` | Coded values (4): `Yes`=Yes, `No`=No, `Various`=Various, `Transit`=Transit. |
| `LET` | `string` | Coded values (1): `LET`=LET. |
| `CANCELLED` | `string` | Coded values (1): `Cancelled`=Cancelled. |
| `TRANSFERRED` | `string` | Coded values (1): `TRANSFERRED`=TRANSFERRED. |
| `UNASSIGNED` | `integer` | Coded values (1): `UNASSIGNED`=Unassigned. |
| `TXDOTHWY` | `string` | Upstream field `TXDOTHWY` (`VARCHAR`); no separate upstream field definition published. |
| `Remarks_1` | `string` | Remarks (upstream field `Remarks_1`). |
| `OTHER_FUNDING` | `string` | Other (upstream field `OTHER_FUNDING`). |
| `Past_2050` | `integer` | Past 2050 (upstream field `Past_2050`). |
| `RSR` | `string` | Upstream field `RSR` (`VARCHAR`); no separate upstream field definition published. |
| `Exempt` | `string` | Upstream field `Exempt` (`VARCHAR`); no separate upstream field definition published. |
| `TransitionPlan_LinkL` | `string` | Link to agency's Transition Plan (upstream field `TransitionPlan_LinkL`). |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `OPEN_DATE` | `integer` | Open Date (upstream field `OPEN_DATE`). |
| `TIP_FY2025_2028` | `string` | Coded values (1): `TIP2025_2028`=TIP 2025-2028. |
| `TIP_FY2027_2030` | `string` | Coded values (1): `TIP2027_2030`=TIP 2027-2030. |
| `TIP_FY2023_2026` | `integer` | TIP FY2023-2026 (upstream field `TIP_FY2023_2026`). |
| `PREVIOUS_TIP_YEAR` | `string` | Coded values (3): `FY_2023_2026`=TIP FY 2023-2026, `FY_2025_2028`=TIP FY 2025-2028, `FY_2027_2030`=TIP FY 2027-2030. |
| `AAMPO_Funds` | `string` | Upstream field `AAMPO_Funds` (`VARCHAR`); no separate upstream field definition published. |
| `TIP_History` | `string` | TIP History (upstream field `TIP_History`). |
| `FUNDTYPE` | `string` | Funding Type (upstream field `FUNDTYPE`). |
| `CMAQ` | `string` | Upstream field `CMAQ` (`VARCHAR`); no separate upstream field definition published. |
| `CRP` | `string` | Upstream field `CRP` (`VARCHAR`); no separate upstream field definition published. |
| `STBG` | `string` | Upstream field `STBG` (`VARCHAR`); no separate upstream field definition published. |
| `TA` | `string` | Upstream field `TA` (`VARCHAR`); no separate upstream field definition published. |
| `OTHER` | `string` | Upstream field `OTHER` (`VARCHAR`); no separate upstream field definition published. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LINESTRING) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking funded and planned highway expansions, interchange upgrades, transit corridors, and bicycle/pedestrian capital projects across the San Antonio metro area.
- Comparing planned transportation capital investments (`TOTAL_PROJECT`) against congested corridors (`aampo-congestion-corridors`) and severe-crash hotspots (`aampo-severe-crashes`).

## Application Limitations & Inappropriate Uses

- Project let dates, funding allocations, and scopes are periodically amended through AAMPO Transportation Policy Board TIP/MTP revisions.
- Some non-corridor planning or programmatic projects may appear as generalized line segments or be excluded from mapped corridor geometry.

## Known Biases, Caveats & Data Preparation

- Mirrored from AAMPO's `TIP_2027_2030_MTP/FeatureServer/0` in `EPSG:4326`; spans the multi-county AAMPO study area (Bexar, Comal, Guadalupe, Kendall).

## Official References & Provenance

- **Authoritative source page:** [https://openmap-nexus-aampo.hub.arcgis.com/](https://openmap-nexus-aampo.hub.arcgis.com/)
- **Producer:** [Alamo Area Metropolitan Planning Organization (AAMPO)](https://www.alamoareampo.org/)
- **License / Terms:** `other` ([Alamo Area Metropolitan Planning Organization (AAMPO) Open Data](https://www.alamoareampo.org/))
