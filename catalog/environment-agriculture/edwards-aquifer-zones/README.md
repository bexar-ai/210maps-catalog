# Edwards Aquifer Recharge, Contributing & Artesian Zones

**[Open in data browser](https://210maps.com/#/environment-agriculture/edwards-aquifer-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Authoritative Edwards Aquifer Authority (EAA) regulatory hydrogeologic zone polygons covering the Contributing Zone, Recharge Zone, Contributing Zone within the Transition Zone, and Artesian Zone across Bexar County and the greater San Antonio–Austin Edwards Aquifer region.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Total area in square miles by Edwards Aquifer hydrogeologic zone
SELECT Name, count(*) AS polygons, ROUND(SUM(Sq_Miles), 1) AS total_sq_miles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet')
GROUP BY Name
ORDER BY total_sq_miles DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-zones/edwards-aquifer-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Name` | `string` | Detailed EAA hydrogeologic zone name (`Recharge Zone`, `Contributing Zone`, `Contributing Zone within the Transition Zone`, `Artesian Zone`). |
| `Symbolize` | `string` | 3-class cartographic grouping (`Recharge Zone`, `Contributing Zone`, `Artesian Zone`). |
| `LabelName` | `string` | Map label text populated on the 3 primary regional zone polygons (NULL on 9 smaller transition/outlier polygons). |
| `Acres` | `double` | Upstream EAA polygon area in acres. |
| `Sq_Ft` | `double` | Upstream EAA polygon area in square feet. |
| `Sq_Miles` | `double` | Upstream EAA polygon area in square miles. |
| `geometry` | `string` | Feature geometry (MultiPolygon, Polygon) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Determining whether a Bexar County parcel, development site, or roadway lies over the environmentally sensitive Edwards Aquifer Recharge Zone, Contributing Zone, or Artesian Zone.
- Supporting impervious-cover screening, karst protection analysis, and regional groundwater conservation education.
- Joining with `edwards-aquifer-wells-springs`, `sara-watersheds`, and `usda-ssurgo-soils` to study karst recharge pathways across northern Bexar County.

## Application Limitations & Inappropriate Uses

- EAA provides these boundaries 'as is' for educational and planning purposes; formal regulatory Recharge Zone boundary determinations for Texas Commission on Environmental Quality (TCEQ) Edwards Aquifer Protection Program (EAPP) permits or SAWS Aquifer Protection compliance require official agency review.
- Note that EAA jurisdictional boundaries differ slightly from TCEQ Edwards Aquifer Protection Program boundaries in certain transition areas (documented in EAA's published comparison note).

## Known Biases, Caveats & Data Preparation

- Reprojected from upstream `EPSG:2278` (NAD83 / Texas South Central) into `EPSG:4326` (WGS84) for universal DuckDB-WASM spatial lookups while preserving exact upstream `Acres`, `Sq_Ft`, and `Sq_Miles` attributes.
- Covers the full multi-county Edwards Aquifer region (`[-100.56, 29.00, -97.84, 30.27]`) rather than clipping at the Bexar County line, preserving hydrologic continuity across the Hill Country contributing catchment.

## Official References & Provenance

- **Authoritative upstream source:** [EAA Official AquiferZones Shapefile Download](https://www.edwardsaquifer.org/wp-content/uploads/2025/12/AquiferZones-1.zip)
- **Producer:** [Edwards Aquifer Authority (EAA)](https://www.edwardsaquifer.org/)
- **License:** `other` ([Edwards Aquifer Authority Open GIS Data Disclaimer](https://www.edwardsaquifer.org/aquifer-science/maps-gis/))
- [Edwards Aquifer Authority Maps & GIS](https://www.edwardsaquifer.org/aquifer-science/maps-gis/) — Official EAA GIS shapefiles and boundary documentation
- [SAWS Edwards Aquifer Protection](https://www.saws.org/conservation/aquifer-protection/) — San Antonio Water System recharge zone protection initiatives
