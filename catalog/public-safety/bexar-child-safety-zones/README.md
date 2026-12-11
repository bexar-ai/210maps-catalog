# Northeast Bexar Suburban Child Safety Zones (Schertz & Universal City)

**[Open in data browser](https://210maps.com/#/public-safety/bexar-child-safety-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified, source-tagged polygon catalog of municipal Child Safety Zone anchor sites across northeast Bexar County suburbs, combining the City of Schertz (`New_Child_Safety_Zones_WFL1/FeatureServer/1`, 113 polygons) and the City of Universal City (`Child_Safe_Zones_Child_Sites/FeatureServer/0`, 41 polygons). Maps 154 public schools, day-care facilities, city parks, trails, swimming pools, playgrounds, HOA parks, and youth recreation venues designated under Texas Health and Safety Code § 481.134 and municipal child safety ordinances.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-child-safety-zones/bexar-child-safety-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `site_name` | `string` | Public school, park, pool, or child-gathering facility name (`Registered Home Day-Care` where individual residential operator names were redacted for privacy). |
| `zone_category` | `string` | Standardized child safety site category across Schertz and Universal City. |
| `statutory_basis` | `string` | Texas Health and Safety Code § 481.134 or municipal child safety ordinance basis cited by the publishing city. |
| `address` | `string` | Public street address of the school, park, or facility (`null` for redacted residential home day-care sites). |
| `municipality` | `string` | Publishing suburban municipality (`Schertz` or `Universal City`). |
| `source_agency` | `string` | Authoritative municipal GIS publisher (`City of Schertz GIS` or `City of Universal City GIS`). |
| `source_layer` | `string` | Upstream ArcGIS FeatureServer service and layer identifier. |
| `source_url` | `string` | Live ArcGIS REST endpoint URL for the upstream source layer. |
| `last_edited` | `string` | Last edit date (`YYYY-MM-DD`) published by the source city when available. |
| `area_sq_miles` | `double` | Site polygon area in square miles computed in `EPSG:2278` (Texas South Central feet). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping statutory child-gathering anchor sites (schools, parks, pools, playgrounds, day-care facilities) across Schertz and Universal City.
- Comparing suburban child safety site footprints against `schertz-pd-beats`, `bexar-suburban-zoning`, and `aampo-severe-crashes` for pedestrian and school-zone safety analysis.

## Application Limitations & Inappropriate Uses

- Represents the two Bexar-area suburban municipalities currently publishing live public Child Safety Zone FeatureServices (Schertz and Universal City); other Bexar cities do not publish open GIS child safety zone layers.
- Polygons represent the underlying protected facility/site footprints rather than statutory 1,000-foot/2,000-foot residence-restriction buffer rings; consult each city's police department or official map for legal compliance determinations.

## Known Biases, Caveats & Data Preparation

- Harmonized in `EPSG:4326` from Schertz (`New_Child_Safety_Zones_WFL1/FeatureServer/1`, 113 polygons) and Universal City (`Child_Safe_Zones_Child_Sites/FeatureServer/0`, 41 polygons) with explicit `municipality`, `source_agency`, `source_layer`, and `source_url` tags on every polygon.
- To protect private resident privacy, individual homeowner names and residential street addresses on licensed home-based day-care sites (14 in Schertz, 2 in Universal City) were redacted to `Registered Home Day-Care` with `address = null`; ArcGIS staff edit-tracking fields (`Creator`, `Editor`) were also stripped.

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/New_Child_Safety_Zones_WFL1/FeatureServer/1](https://services.arcgis.com/NGuKzvJQy9g5KIWy/arcgis/rest/services/New_Child_Safety_Zones_WFL1/FeatureServer/1)
- **Producer:** [City of Schertz GIS & City of Universal City GIS](https://www.schertz.com/)
- **License / Terms:** `other` ([City of Schertz & City of Universal City Public GIS Open Data](https://www.schertz.com/))
