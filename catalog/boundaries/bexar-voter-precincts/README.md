# Bexar County Voter Precincts

**[Open in data browser](https://210maps.com/#/boundaries/bexar-voter-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Official Bexar County election voter precinct boundaries published by Bexar County GIS and the Bexar County Elections Department. Precincts align with county commissioner, municipal, legislative, and school district boundaries for election administration.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-voter-precincts/bexar-voter-precincts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-voter-precincts/bexar-voter-precincts.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-voter-precincts/bexar-voter-precincts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `NAME` | `string` | Upstream field `NAME` (`VARCHAR`); no separate upstream field definition published. |
| `Shape.STArea()` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape.STLength()` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping precinct-level election turnout, ballot results, and voter registration trends across Bexar County.
- Identifying voting precinct assignments alongside City Council and County Commissioner districts.

## Application Limitations & Inappropriate Uses

- Voter precinct lines are periodically adjusted after redistricting or municipal annexations; verify current polling assignments directly with the Bexar County Elections Department before voting.

## Known Biases, Caveats & Data Preparation

- Published by Bexar County GIS on `maps.bexar.org` (`EL/VoterPrecincts/MapServer/0`).

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/datasets/2b51eba8bf8c4f1495aa53055abbf23c_0](https://gis-bexar.opendata.arcgis.com/datasets/2b51eba8bf8c4f1495aa53055abbf23c_0)
- **Producer:** [Bexar County Elections Department / Bexar County GIS](https://www.bexar.org/1568/Elections-Department)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
