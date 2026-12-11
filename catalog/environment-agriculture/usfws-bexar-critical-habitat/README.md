# USFWS Endangered Species Final Critical Habitat (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usfws-bexar-critical-habitat/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

All 9 U.S. Fish and Wildlife Service (USFWS) Final Endangered Species Act (ESA) Critical Habitat feature polygons intersecting Bexar County, covering 8 federally endangered Bexar County karst cave invertebrates (Robber Baron Cave Meshweaver, Madla Cave Meshweaver, Government Canyon Bat Cave Spider & Meshweaver, Helotes Mold Beetle, Cokendolpher Cave Harvestman, Rhadine exilis, and Rhadine infernalis) and 1 endangered plant (Bracted Twistflower).

Major land-development, highway, and groundwater regulatory constraint layer across northern and northwestern Bexar County (Stone Oak, Helotes, Government Canyon, Camp Bullis, and Alamo Heights / Robber Baron Cave). Note that the endangered Golden-cheeked Warbler does not have USFWS-designated Critical Habitat polygons under the ESA.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/usfws-bexar-critical-habitat.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT comname, sciname, species_group, listing_status, fedreg, pubdate, area_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usfws-bexar-critical-habitat/usfws-bexar-critical-habitat.parquet')
ORDER BY species_group, comname;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | Upstream ArcGIS feature identifier. |
| `display_name` | `string` | Clean human-readable species label (substitutes scientific name + '(Cave Beetle)' where upstream `comname` is `[no common name] Beetle`). |
| `comname` | `string` | Upstream USFWS common species name. |
| `sciname` | `string` | Scientific species binomial name. |
| `species_group` | `string` | Derived ecological grouping (`Bexar Karst Invertebrate`, `Edwards Aquifer Springs Species`, `Endangered Plant`). |
| `spcode` | `string` | USFWS ECOS species code. |
| `entity_id` | `integer` | USFWS ECOS numeric entity identifier. |
| `listing_status` | `string` | Federal Endangered Species Act listing status (`Endangered`, `Threatened`). |
| `status` | `string` | Critical habitat rulemaking status (`Final`). |
| `singlmulti` | `string` | Indicates whether the upstream polygon is a single-unit (`SINGLE`) or dissolved multi-unit (`MULTI`) feature. |
| `unit` | `string` | Critical habitat unit code where published on the national layer. |
| `unitname` | `string` | Critical habitat unit name where published on the national layer. |
| `fedreg` | `string` | Federal Register final rule citation (volume and page). |
| `pubdate` | `string` | Federal Register publication date (`YYYYMMDD`). |
| `leadoffice` | `integer` | USFWS lead regional/ecological services office code. |
| `area_acres` | `double` | Total polygon footprint area in acres computed in `EPSG:2278` (note: polygons may extend across adjacent counties). |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Early-stage ESA Section 7 and Section 10 development screening across the northern Bexar County karst belt.
- Overlaying endangered karst invertebrate critical habitat with `usgs-bexar-geology-karst` and `edwards-aquifer-zones`.
- Conservation land acquisition planning around Government Canyon State Natural Area and Camp Bullis.

## Application Limitations & Inappropriate Uses

- For legally binding Endangered Species Act consultations, always run an official species list through USFWS IPaC (`https://ipac.ecosphere.fws.gov/`) and consult the Federal Register rule cited in `fedreg`.
- Several Bexar karst invertebrate polygons overlap the same cave clusters; do not sum `area_acres` across species without dissolving geometries first.
- The Golden-cheeked Warbler occurs in northwest Bexar County but has no designated Critical Habitat polygons under the ESA, so absence from this layer does not imply absence of protected species.

## Known Biases, Caveats & Data Preparation

- Filtered spatially to Final Critical Habitat polygons intersecting Bexar County; multi-county polygons (e.g., Edwards Aquifer springs species) retain their full upstream geometry.
- Upstream USFWS boilerplate strings (`Please check current species specific shapefile`) were converted to `NULL` for clean filtering.

## Official References & Provenance

- **Authoritative upstream source:** [USFWS ECOS Final Critical Habitat ArcGIS FeatureServer Layer 0](https://services.arcgis.com/QVENGdaPbd4LUkLV/arcgis/rest/services/USFWS_Critical_Habitat/FeatureServer/0)
- **Producer:** [U.S. Fish and Wildlife Service (USFWS)](https://ecos.fws.gov/ecp/report/table/critical-habitat.html)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.fws.gov/guidance/policies/data-stewardship))
- [USFWS ECOS Critical Habitat Portal](https://ecos.fws.gov/ecp/report/table/critical-habitat.html) — Official species-specific critical habitat shapefiles and Federal Register rules
- [USFWS IPaC (Information for Planning and Consultation)](https://ipac.ecosphere.fws.gov/) — Official federal ESA project screening tool
