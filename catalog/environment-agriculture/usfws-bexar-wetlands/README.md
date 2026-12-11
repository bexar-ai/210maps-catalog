# USFWS National Wetlands Inventory (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usfws-bexar-wetlands/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Complete U.S. Fish and Wildlife Service (USFWS) National Wetlands Inventory (NWI) for Bexar County comprising 10,447 Cowardin-classified wetland and deepwater habitat polygons (17,648.1 total mapped acres), including riverine channels, freshwater ponds, emergent and forested/shrub wetlands, and reservoirs (Calaveras, Braunig, Mitchell, Woodlawn).

Mirrored directly from the authoritative USFWS/USGS Wetlands MapServer and clipped to features intersecting the official Bexar County boundary, Hilbert-sorted in 8,192-row groups for fast spatial queries.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/usfws-bexar-wetlands.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT WETLAND_TYPE, count(*) AS polygons, round(sum(ACRES), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-wetlands/usfws-bexar-wetlands.parquet')
GROUP BY WETLAND_TYPE
ORDER BY polygons DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | Upstream ArcGIS feature identifier. |
| `ATTRIBUTE` | `string` | Full Cowardin et al. (1979) wetland classification code (e.g., `PUBHh`, `R4SBC`, `PFO1A`, `L1UBHh`). |
| `WETLAND_TYPE` | `string` | Human-readable USFWS wetland group (`Riverine`, `Freshwater Pond`, `Freshwater Forested/Shrub Wetland`, `Freshwater Emergent Wetland`, `Lake`, `Other`). |
| `cowardin_system` | `string` | Top-level Cowardin ecological system decoded from `ATTRIBUTE` (`Palustrine`, `Riverine`, `Lacustrine`). |
| `ACRES` | `double` | Mapped wetland feature area in acres. |
| `QAQC_CODE` | `integer` | USFWS quality-assurance review code where populated. |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Preliminary Clean Water Act Section 404 wetland screening for residential, industrial, and transportation projects.
- Mapping riparian corridors, stock ponds, and urban lakes across the San Antonio, Medina, Leon, Salado, and Cibolo watersheds.
- Evaluating stormwater retention, green infrastructure, and wildlife habitat connectivity across Bexar County.

## Application Limitations & Inappropriate Uses

- NWI polygons are photo-interpreted planning inventories — they are NOT formal USACE jurisdictional wetland delineations under the Clean Water Act.
- Ephemeral/intermittent headwater creeks in semi-arid south-central Texas can be under-mapped or mapped at narrow scales; conduct field wetland delineations for permitting.

## Known Biases, Caveats & Data Preparation

- Fetched via parallel spatial tiling over Bexar County and deduplicated by `OBJECTID`, yielding 10,447 polygons intersecting the Bexar County boundary.
- Decoded `cowardin_system` from the leading letter of `ATTRIBUTE` for simpler grouping alongside `WETLAND_TYPE`.

## Official References & Provenance

- **Authoritative upstream source:** [USFWS National Wetlands Inventory MapServer Layer 0 (fwspublicservices.wim.usgs.gov)](https://fwspublicservices.wim.usgs.gov/wetlandsmapservice/rest/services/Wetlands/MapServer/0)
- **Producer:** [U.S. Fish and Wildlife Service (USFWS)](https://www.fws.gov/program/national-wetlands-inventory)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.fws.gov/program/national-wetlands-inventory/wetlands-data))
- [USFWS National Wetlands Inventory](https://www.fws.gov/program/national-wetlands-inventory) — Official NWI program documentation and Cowardin classification guide
- [USFWS Wetlands Mapper](https://fwsprimary.wim.usgs.gov/wetlands/apps/wetlands-mapper/) — Interactive federal NWI viewer
