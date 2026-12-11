# FEMA National Flood Hazard Layer (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/fema-floodplains/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Regulatory FEMA National Flood Hazard Layer (NFHL) flood hazard zone polygons for Bexar County (`DFIRM_ID='48029C'`), including 100-year Special Flood Hazard Areas (Zones AE, A, AO, AH), regulatory floodways, 500-year moderate-risk zones (0.2% annual chance), future-conditions floodplains, and Zone X minimal-hazard areas.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Breakdown of Bexar County flood hazard polygons and total acreage by zone & subtype
SELECT FLD_ZONE, ZONE_SUBTY, SFHA_TF, count(*) AS polygons, ROUND(SUM(AreaAcres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet')
GROUP BY 1, 2, 3
ORDER BY total_acres DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/fema-floodplains/fema-floodplains.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | FEMA NFHL ArcGIS sequential object identifier. |
| `DFIRM_ID` | `string` | FEMA Digital Flood Insurance Rate Map county identifier (`48029C` = Bexar County, TX). |
| `VERSION_ID` | `string` | FEMA NFHL database schema version tag for the underlying study or LOMR. |
| `FLD_AR_ID` | `string` | Unique FEMA flood hazard polygon identifier within the Bexar County DFIRM. |
| `STUDY_TYP` | `string` | FEMA study classification describing whether Base Flood Elevations (BFEs) and floodways were modeled. |
| `FLD_ZONE` | `string` | FEMA flood zone code: `AE` (1% annual chance with BFE), `A` (1% approximate), `AO` (1% sheet flow), `AH` (1% shallow ponding), `X` (outside 1% SFHA; see `ZONE_SUBTY`). |
| `ZONE_SUBTY` | `string` | Detailed flood zone subtype (`FLOODWAY`, `1 PCT FUTURE CONDITIONS`, `0.2 PCT ANNUAL CHANCE FLOOD HAZARD`, `AREA OF MINIMAL FLOOD HAZARD`, `1 PCT DEPTH LESS THAN 1 FOOT`). |
| `SFHA_TF` | `string` | Special Flood Hazard Area indicator (`T` = inside 100-year regulatory floodplain requiring flood insurance for federally backed mortgages; `F` = outside). |
| `STATIC_BFE` | `double` | Static Base Flood Elevation in feet (populated only for ponding/static-BFE zones; NULL elsewhere). |
| `V_DATUM` | `string` | Vertical datum for `STATIC_BFE` (`NAVD88` where populated). |
| `DEPTH` | `double` | Sheet-flow flood depth in feet for Zone AO polygons. |
| `LEN_UNIT` | `string` | Length unit for `STATIC_BFE` and `DEPTH` (`Feet` where populated). |
| `VELOCITY` | `double` | Sheet-flow velocity attribute (largely unpopulated in Bexar County). |
| `VEL_UNIT` | `string` | Velocity measurement unit (unpopulated in Bexar County). |
| `AR_REVERT` | `string` | Zone AR reversion flood zone code (unpopulated in Bexar County). |
| `AR_SUBTRV` | `string` | Zone AR reversion subtype (unpopulated in Bexar County). |
| `BFE_REVERT` | `double` | Zone AR reversion Base Flood Elevation (unpopulated in Bexar County). |
| `DEP_REVERT` | `double` | Zone AR reversion depth (unpopulated in Bexar County). |
| `DUAL_ZONE` | `string` | Dual flood zone flag (`F` where populated). |
| `SOURCE_CIT` | `string` | FEMA source citation linking the polygon to a FIRM study or Letter of Map Revision (LOMC/LOMR). |
| `GlobalID` | `string` | ArcGIS globally unique identifier (UUID). |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `AreaAcres` | `double` | Polygon area in acres computed in `EPSG:2278` (NAD83 / Texas South Central). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Screening properties, buildings, and development proposals against FEMA 100-year (`SFHA_TF='T'`) and 500-year flood hazard zones across Bexar County.
- Overlaying regulatory floodways (`ZONE_SUBTY='FLOODWAY'`) with road networks, HALT low-water crossing sensors, and historic flood fatality locations.
- Comparing current 1% annual-chance floodplains (`FLD_ZONE IN ('AE','A','AO','AH')`) against `1 PCT FUTURE CONDITIONS` polygons for watershed resilience planning.

## Application Limitations & Inappropriate Uses

- Digital GIS mirrors are for screening, planning, and analysis only — official flood insurance determinations and mortgage compliance require checking the effective FEMA Flood Insurance Rate Map (FIRM) panel and Letters of Map Revision (LOMRs) at the FEMA Flood Map Service Center.
- Floodplain geometry vertices were exported at 6 decimal degrees (~0.11 m precision); survey-grade Base Flood Elevation (BFE) disputes require official FIRM profiles and licensed Elevation Certificates.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84) with `AreaAcres` pre-computed in `EPSG:2278` (NAD83 / Texas South Central, US survey feet).
- Upstream FEMA sentinel values (`-9999`) in `STATIC_BFE`, `DEPTH`, `VELOCITY`, `BFE_REVERT`, and `DEP_REVERT` were normalized to `NULL` (note 17 rows retain upstream `+9999` in `VELOCITY`/`DEP_REVERT` where FEMA did not negate the sentinel).
- `FLD_ZONE='X'` covers both minimal-hazard areas AND moderate-risk 500-year / future-conditions polygons; always filter on `ZONE_SUBTY` or `SFHA_TF='T'` when isolating flood-risk areas.

## Official References & Provenance

- **Authoritative upstream source:** [FEMA NFHL MapServer Layer 28 (Flood Hazard Zones)](https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28)
- **Producer:** [Federal Emergency Management Agency (FEMA)](https://msc.fema.gov/portal/home)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 USC 105) / FEMA Open Data Terms](https://www.fema.gov/about/openfema/terms-conditions))
- [FEMA Flood Map Service Center (MSC)](https://msc.fema.gov/portal/home) — Authoritative effective FIRM panels, LOMRs, and countywide NFHL downloads
- [FEMA NFHL GIS Services](https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer) — Live federal ArcGIS MapServer hosting S_Fld_Haz_Ar (Layer 28)
- [San Antonio River Authority Floodplain Viewer](https://www.sariverauthority.org/flood-safety/flood-maps/) — Local Bexar County floodplain guidance and watershed master plans
