# Bexar County Early Voting & Election Day Polling Locations

**[Open in data browser](https://210maps.com/#/boundaries/bexar-polling-locations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified countywide point layer combining Bexar County Early Voting locations (`EL/PollingLocationsEarly`) and Election Day Vote Centers (`EL/PollingLocationsElectionDay`), tagged by `voting_type`. Because Bexar County operates countywide Vote Centers, registered voters can cast ballots at any active site during the respective voting period.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-polling-locations/bexar-polling-locations.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-polling-locations/bexar-polling-locations.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-polling-locations/bexar-polling-locations.parquet') d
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
| `NAME` | `string` | Polling facility or public venue name. |
| `LABEL` | `string` | Map display label for the polling site. |
| `ADDRESS` | `string` | Street address of the voting location. |
| `CITY` | `string` | Municipality of the polling site (title-cased). |
| `COUNTY` | `string` | Upstream field `COUNTY` (`VARCHAR`); no separate upstream field definition published. |
| `STATE` | `string` | Upstream field `STATE` (`VARCHAR`); no separate upstream field definition published. |
| `ZIP` | `string` | 5-digit postal ZIP code. |
| `ACTIVE` | `string` | Whether the polling site is currently marked active by Bexar County Elections (`Yes`/`No`). |
| `DETAILS` | `string` | Posted operating hours or site instructions from Bexar County Elections. |
| `LINK` | `string` | External map or directions URL provided by Bexar County Elections. |
| `PCODE` | `string` | Upstream field `PCODE` (`VARCHAR`); no separate upstream field definition published. |
| `TEAMS_CODE` | `string` | Upstream field `TEAMS_CODE` (`VARCHAR`); no separate upstream field definition published. |
| `voting_type` | `string` | Merged election schedule type: `Early Voting` (EL/PollingLocationsEarly) or `Election Day` (EL/PollingLocationsElectionDay). |
| `source_layer` | `string` | Upstream Bexar County GIS MapServer layer identifier. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating geographic accessibility and transit/walking-distance coverage of Early Voting sites and Election Day Vote Centers across Bexar County.
- Comparing polling site distribution with precinct-level voter turnout (`bexar-elections-2024`) and VIA transit stops.

## Application Limitations & Inappropriate Uses

- Polling locations and operating hours change between primary, municipal, runoff, and general elections; always verify active sites directly with Bexar County Elections before voting.
- Facilities serving both Early Voting and Election Day appear as separate source-tagged records (`Early Voting` and `Election Day`) with distinct schedule details.

## Known Biases, Caveats & Data Preparation

- Merged from `maps.bexar.org/arcgis/rest/services/EL/PollingLocationsEarly/MapServer/0` and `EL/PollingLocationsElectionDay/MapServer/0` in native `EPSG:2278`.

## Official References & Provenance

- **Authoritative source page:** [https://www.bexar.org/1568/Elections-Department](https://www.bexar.org/1568/Elections-Department)
- **Producer:** [Bexar County Elections Department / Bexar County GIS](https://www.bexar.org/1568/Elections-Department)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
