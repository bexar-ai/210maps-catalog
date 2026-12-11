# USACE National Inventory of Dams (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usace-bexar-dams/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

All 68 dams in Bexar County from the U.S. Army Corps of Engineers (USACE) National Inventory of Dams (NID), including 41 High Hazard Potential dams (such as Olmos Dam, Calaveras Dam, and Braunig Lake Dam) and 27 USDA-NRCS watershed flood-control structures across Salado, Martinez, and Calaveras creeks.

Filtered strictly to `COUNTYSTATE = 'Bexar, Texas'`, preserving engineering dimensions (height, crest length, storage, drainage area), TCEQ state regulation status, EAP preparedness, and USDA-NRCS PL-566 watershed flood-control authorizations.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT HAZARD_POTENTIAL, count(*) AS dams,
       count(*) FILTER (WHERE is_nrcs_watershed_dam) AS nrcs_dams,
       round(sum(NID_STORAGE), 0) AS total_storage_acft
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet')
GROUP BY HAZARD_POTENTIAL
ORDER BY dams DESC;
```

### Spatial Join Example

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT d.NAME, d.RIVER_OR_STREAM, d.HAZARD_POTENTIAL, d.NID_HEIGHT, d.NID_STORAGE, w.Label AS watershed
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usace-bexar-dams/usace-bexar-dams.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-watersheds/sara-watersheds.parquet') w
  ON ST_Intersects(d.geometry, w.geometry)
WHERE d.HAZARD_POTENTIAL = 'High'
ORDER BY d.NID_STORAGE DESC NULLS LAST
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `NIDID` | `string` | Unique USACE National Inventory of Dams identifier (e.g., `TX01501`). |
| `NAME` | `string` | Official dam structure name (e.g., `Olmos Dam`, `Calaveras Dam`). |
| `OTHER_NAMES` | `integer` | Alternate or historical dam name(s). |
| `RIVER_OR_STREAM` | `string` | Impounded river, creek, or tributary name. |
| `CITY` | `string` | Nearest city or town. |
| `COUNTYSTATE` | `string` | County and state (`Bexar, Texas`). |
| `HAZARD_POTENTIAL` | `string` | Downstream failure consequence classification (`High`, `Significant`, `Low`) — reflects potential downstream loss of life/property, NOT structural condition. |
| `CONDITION_ASSESSMENT` | `string` | Engineering condition rating (`Satisfactory`, `Fair`, `Poor`, `Unsatisfactory`, or `Not Rated`). |
| `PRIMARY_PURPOSE` | `string` | Primary operational purpose (`Flood Risk Reduction`, `Recreation`, `Fire Protection, Stock, Or Small Fish Pond`, `Water Supply`, etc.). |
| `PURPOSES` | `string` | Full comma-separated list of dam purposes. |
| `PRIMARY_DAM_TYPE` | `string` | Primary structural type (`Earth`, `Concrete`, `Gravity`, etc.). |
| `PRIMARY_OWNER_TYPE` | `string` | Primary ownership category (`Local Government`, `Private`, `Public Utility`, `Federal`, `State`). |
| `OWNER_TYPES` | `string` | All applicable ownership categories. |
| `NID_HEIGHT` | `integer` | Official NID dam height in feet (maximum of structural and hydraulic height). |
| `DAM_HEIGHT` | `integer` | Reported dam height in feet. |
| `DAM_LENGTH` | `double` | Crest length of the dam in feet. |
| `NID_STORAGE` | `double` | Official maximum impoundment storage capacity in acre-feet. |
| `MAX_STORAGE` | `double` | Maximum storage capacity at top of dam in acre-feet. |
| `NORMAL_STORAGE` | `double` | Normal pool storage capacity in acre-feet. |
| `SURFACE_AREA` | `double` | Normal reservoir surface area in acres. |
| `DRAINAGE_AREA` | `double` | Upstream contributing drainage area in square miles. |
| `MAX_DISCHARGE` | `double` | Maximum spillway discharge capacity in cubic feet per second (cfs). |
| `YEAR_COMPLETED` | `double` | Year original dam construction completed. |
| `YEARS_MODIFIED` | `string` | Year(s) of major rehabilitation or structural modification. |
| `SPILLWAY_TYPE` | `string` | Spillway control type (`Controlled`, `Uncontrolled`, `None`). |
| `OUTLET_GATES` | `string` | Outlet gate configuration description. |
| `EAP_PREPARED` | `integer` | Whether an Emergency Action Plan (EAP) is prepared (`Yes`, `No`, `Not Required`). |
| `LAST_INSPECTION_DATE` | `string` | UTC ISO-8601 date of the most recent recorded dam safety inspection. |
| `STATE_REGULATED` | `string` | Whether the dam is regulated under Texas (TCEQ) dam safety rules (`Yes`/`No`). |
| `STATE_REGULATORY_AGENCY` | `string` | State dam safety authority (`Texas Commission on Environmental Quality`). |
| `FEDERALLY_REGULATED_DAM` | `string` | Whether the dam is federally regulated (`Yes`/`No`). |
| `NRCS_WATERSHED_DAM_AUTH` | `string` | USDA-NRCS Small Watershed Program authorization law (e.g., `PL 83-566`, `PL 78-534`) for NRCS floodwater retarding structures. |
| `is_nrcs_watershed_dam` | `boolean` | Derived boolean indicating whether the structure is a USDA-NRCS federally assisted watershed flood-control dam. |
| `OPERATIONAL_STATUS` | `string` | Current operational or regulatory status. |
| `DATA_UPDATED` | `string` | UTC ISO-8601 timestamp when USACE last updated the NID record. |
| `WEBSITE_URL` | `string` | State dam safety reference URL. |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Mapping High Hazard Potential dams and aging USDA-NRCS floodwater retarding structures across Salado Creek, Martinez Creek, and Olmos Basin.
- Analyzing reservoir storage (`NID_STORAGE`), dam age (`YEAR_COMPLETED`), and Emergency Action Plan (`EAP_PREPARED`) readiness.
- Pairing dam locations with downstream `sara-flood-damage-centers` and `fema-floodplains`.

## Application Limitations & Inappropriate Uses

- `HAZARD_POTENTIAL` ('High', 'Significant', 'Low') measures the potential downstream consequences of a hypothetical dam failure — it is NOT a rating of structural deficiency or imminent failure risk.
- Sensitive inundation maps and detailed inspection reports are excluded from public NID feeds by federal/state policy.

## Known Biases, Caveats & Data Preparation

- Filtered strictly via `COUNTYSTATE = 'Bexar, Texas'` (exact 68 dams); nearby Medina Dam sits in Medina County just west of Bexar.
- Epoch-millisecond ArcGIS date fields (`DATA_UPDATED`, `LAST_INSPECTION_DATE`, etc.) are normalized to UTC ISO-8601 strings; redundant `LATITUDE`/`LONGITUDE` columns are dropped in favor of `EPSG:4326` geometry.

## Official References & Provenance

- **Authoritative upstream source:** [USACE National Inventory of Dams (NID_v1) ArcGIS FeatureServer Layer 0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/NID_v1/FeatureServer/0)
- **Producer:** [U.S. Army Corps of Engineers (USACE)](https://nid.sec.usace.army.mil/)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://nid.sec.usace.army.mil/))
- [USACE National Inventory of Dams Portal](https://nid.sec.usace.army.mil/) — Official federal dam inventory and definitions
- [TCEQ Dam Safety Program](https://www.tceq.texas.gov/compliance/investigation/damsafetyprog.html) — Texas state regulatory oversight for non-federal dams
