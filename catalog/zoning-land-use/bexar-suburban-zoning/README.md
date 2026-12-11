# Bexar County Suburban Municipal Zoning (6 Live Cities)

**[Open in data browser](https://210maps.com/#/zoning-land-use/bexar-suburban-zoning/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified, source-tagged suburban municipal zoning polygon dataset harmonizing all six Bexar County suburban municipalities that publish live public ArcGIS zoning FeatureServices: Universal City (Oct 2026), Live Oak (2023), Selma, Windcrest, Fair Oaks Ranch, and Von Ormy. Standardizes disparate city zoning ordinances into a common schema (`municipality`, `zone_code`, `zone_label`, `zone_category`) to fill suburban zoning enclaves and corridor gaps outside City of San Antonio zoning limits.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/bexar-suburban-zoning/bexar-suburban-zoning.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `municipality` | `string` | Suburban Bexar County municipality (`Universal City`, `Live Oak`, `Selma`, `Windcrest`, `Fair Oaks Ranch`, or `Von Ormy`). |
| `zone_code` | `string` | Municipal zoning district or land-use code published by the city. |
| `zone_label` | `string` | Full municipal zoning district description published by the city. |
| `zone_category` | `string` | Standardized cross-municipality zoning category harmonizing all 6 cities' zoning codes. |
| `overlay` | `string` | Additional municipal or military overlay designation where published (e.g., JBSA-Randolph AICUZ status in Universal City or Live Oak overlay). |
| `area_acres` | `double` | Polygon area in acres computed in `EPSG:2278` (Texas South Central feet). |
| `source_layer` | `string` | Upstream municipal ArcGIS FeatureServer layer identifier. |
| `source_url` | `string` | Live municipal ArcGIS REST endpoint URL. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Extending parcel and neighborhood zoning lookups beyond City of San Antonio limits into northeast I-35 suburbs (Universal City, Live Oak, Selma, Windcrest), northwest Hill Country (Fair Oaks Ranch), and southwest Bexar County (Von Ormy).
- Cross-city land-use comparison using standardized `zone_category` classes alongside JBSA compatibility overlays and AAMPO transportation corridors.

## Application Limitations & Inappropriate Uses

- Covers the 6 Bexar County suburban cities with live public vector REST endpoints; other suburban cities (such as Alamo Heights, Converse, Helotes, Leon Valley, and Schertz) currently publish zoning only as PDFs or offline servers.
- Normalized `zone_category` is an analytical crosswalk; consult each city's official Unified Development Code and zoning map before making legal or permitting determinations.
- Von Ormy parcels reflect municipal land-use parcel classifications (`SFR`, `COM`, `MU`, `MHP`, `CITY`) from its consultant-hosted public AGOL service.

## Known Biases, Caveats & Data Preparation

- Harmonized in `EPSG:4326` from 6 municipal ArcGIS Online FeatureServices with explicit `municipality`, `source_layer`, and `source_url` provenance on every polygon.
- All residential owner names and mailing addresses present in upstream Selma and Von Ormy parcel-backed layers were strictly excluded prior to ingestion.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Cities of Universal City, Live Oak, Selma, Windcrest, Fair Oaks Ranch & Von Ormy](https://universal-city.maps.arcgis.com/)
- **License / Terms:** `other` ([Municipal ArcGIS Open Data (Universal City, Live Oak, Selma, Windcrest, Fair Oaks Ranch, Von Ormy)](https://gis-bexar.opendata.arcgis.com/))
