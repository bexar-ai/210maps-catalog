# SARA River Parks, Paddling Trails & Mission Reach Access (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-river-parks-paddling/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Unified San Antonio River Authority (SARA) river recreation dataset for Bexar County combining 9 river park polygons, 8 official paddling trail segments from SARA's enterprise GIS (`WPO/Paddling_Trails`), 45 Mission Reach trail segments, 9 kayak/canoe river access points, 4 Mission portals, and 45 trailhead parking, pavilion, restroom, and water fountain points.

Merges SARA's ArcGIS Online (`Park_Boundaries`, `SARAMissionReachData`) and enterprise GIS (`wa3.sara-tx.org` `WPO/Paddling_Trails`) into one unified, mixed-geometry GeoParquet and vector-tile layer for the Museum Reach, King William, Mission Reach, and downstream Bexar river parks.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/sara-river-parks-paddling.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT feature_category, count(*) AS features,
       round(sum(acreage), 1) AS park_acres,
       round(sum(stream_miles), 2) AS paddling_miles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-river-parks-paddling/sara-river-parks-paddling.parquet')
GROUP BY feature_category
ORDER BY features DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `feature_category` | `string` | Normalized recreation layer category (`River Park`, `Paddling Trail`, `Mission Reach Trail`, `River Access Point`, `Mission Portal`, `Parking & Amenities`). |
| `source_layer` | `string` | Originating SARA ArcGIS service layer name. |
| `name` | `string` | Park, paddling trail, Mission portal, or amenity name. |
| `segment_or_subtype` | `string` | Paddling trail reach segment, park status, or Mission Reach amenity subtype. |
| `status` | `string` | Operational status (`Existing`, etc.). |
| `difficulty` | `string` | Paddling trail difficulty rating (e.g., `Beginner Friendly`) where applicable. |
| `float_time` | `string` | Estimated paddling float duration string (e.g., `1-2 hours`) for paddling trail reaches. |
| `stream_miles` | `double` | Paddling trail reach length in river miles. |
| `acreage` | `double` | Published park acreage for `River Park` polygon features. |
| `owner_maintainer` | `string` | Owning or maintaining agency (`River Authority`, `San Antonio River Authority`, etc.). |
| `description` | `string` | Narrative description, trail notes, or amenity type. |
| `website` | `string` | Official SARA park or paddling trail web page. |
| `geometry` | `string` | Feature geometry (Mixed (Polygon, LineString, Point)) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Planning kayak/canoe trips along the King William, Mission Reach, and Espada paddling trails with verified put-in/take-out river access points.
- Mapping trailhead parking, restrooms, water fountains, and San Antonio Missions World Heritage portals along the 8-mile Mission Reach.
- Evaluating riverfront park access alongside `sara-water-quality-stations` bacteria readings.

## Application Limitations & Inappropriate Uses

- Contains mixed geometry types (`Polygon`, `LineString`, `Point`) in one file — filter by `feature_category` or `ST_GeometryType(geometry)` before polygon-only or line-only operations.
- Always verify current river flow, construction detours, and bacteria advisories with SARA before paddling.

## Known Biases, Caveats & Data Preparation

- Internal ArcGIS editor username fields (`created_user`, `last_edited_user`) were stripped during ingestion.
- Spatially filtered to Bexar County; downstream Wilson/Karnes/Goliad County SARA river parks are excluded.

## Official References & Provenance

- **Authoritative upstream source:** [SARA Park_Boundaries, WPO/Paddling_Trails & SARAMissionReachData FeatureServers](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/Park_Boundaries/FeatureServer/0)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/parks-trails/)
- **License:** `other` ([San Antonio River Authority Public Open Data](https://www.sariverauthority.org/data-hub/))
- [SARA Parks & Trails Guide](https://www.sariverauthority.org/parks-trails/) — Official visitor maps, paddling guides, and park hours
- [SARA Enterprise Paddling Trails Service](https://wa3.sara-tx.org/wa3/rest/services/WPO/Paddling_Trails/FeatureServer/2) — Official SARA WPO/Paddling_Trails FeatureServer
