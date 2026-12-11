# Joint Base San Antonio (JBSA) Military Compatibility, Dark-Sky & AICUZ Zones

**[Open in data browser](https://210maps.com/#/boundaries/jbsa-military-compatibility/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified, source-tagged polygon catalog of Joint Base San Antonio (JBSA) installation boundaries and military compatibility regulatory zones across Bexar and Kendall counties. Integrates 13 live public GIS layers covering JBSA-Lackland, JBSA-Randolph, JBSA-Fort Sam Houston, JBSA-Camp Bullis, and Martindale Army Airfield: military base footprints, CoSA Military Lighting Overlay Districts (MLOD), Military Airport Overlay Zones (MAOZ), 5-mile Military Protection Areas (MPA), Airport Hazard Overlay District (AHOD), Bexar County Military Lighting Regions (MLR 1–3 / COMPA), Kendall County's 5-mile Camp Bullis Dark-Sky Buffer, and JBSA-Randolph AICUZ Accident Potential Zones (APZs) and Clear Zones.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/jbsa-military-compatibility/jbsa-military-compatibility.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `zone_name` | `string` | Descriptive name of the military installation footprint or compatibility overlay zone. |
| `zone_code` | `string` | Regulatory overlay or buffer code (e.g., `MAOZ-1`, `ETJMPA-1`, `MLR 1`, `APZ-1`, `CZ-1`, `DARKSKY-5MI`). |
| `zone_category` | `string` | Standardized compatibility zone classification across all 13 authoritative public sources. |
| `installation` | `string` | Associated Joint Base San Antonio (JBSA) installation or regional airfield. |
| `buffer_miles` | `string` | Published buffer distance band in miles where specified (e.g., `0-3`, `3-5`, `0-5 mi`). |
| `ordinance_status` | `string` | Adoption status or municipal ordinance reference when published upstream. |
| `source_agency` | `string` | Publishing public agency (Bexar County GIS, Bexar County Public Works, City of San Antonio, City of Universal City, or Kendall County GIS). |
| `source_layer` | `string` | Upstream ArcGIS service and layer name. |
| `source_url` | `string` | Live ArcGIS REST endpoint URL for the upstream source layer. |
| `area_sq_miles` | `double` | Polygon area in square miles computed in `EPSG:2278` (Texas South Central feet). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Real-estate due diligence, outdoor dark-sky lighting ordinance checks (Camp Bullis and Lackland Annex), and airport height/land-use compatibility screening.
- Overlaying military protection buffers with suburban zoning (`bexar-suburban-zoning`), parcels, and planned regional capital improvements.

## Application Limitations & Inappropriate Uses

- Compatibility zones overlap across municipal and county jurisdictions; verify binding lighting, height, and land-use ordinances directly with CoSA Development Services, Bexar County Public Works, Universal City, or Kendall County before permitting.
- AACOG's Joint Land Use Study (JLUS) acoustic noise-contour FeatureServer is token-gated upstream and is not included in this public layer.

## Known Biases, Caveats & Data Preparation

- Unified from 13 live no-token ArcGIS REST layers and stored in `EPSG:4326` with explicit `source_agency`, `source_layer`, and `source_url` provenance on every polygon.
- Universal City's JBSA-Randolph `AICUZ_APZs` and `AICUZ_ClearZones` are published upstream as closed boundary polylines and were polygonized cleanly with `shapely.polygonize` into valid polygons.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County GIS / City of San Antonio / City of Universal City / Kendall County GIS](https://www.bexar.org/1713/Public-Works)
- **License / Terms:** `other` ([Bexar County, City of San Antonio, Universal City & Kendall County Public GIS Open Data](https://gis-bexar.opendata.arcgis.com/))
