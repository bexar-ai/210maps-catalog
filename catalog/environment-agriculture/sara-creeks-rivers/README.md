# SARA Creeks & Rivers (San Antonio River Basin)

**[Open in data browser](https://210maps.com/#/environment-agriculture/sara-creeks-rivers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

236 named creeks, rivers, and tributary hydrography reaches across the San Antonio River Basin published by the San Antonio River Authority (SARA), derived from the USGS National Hydrography Dataset (NHD) and enriched with computed reach lengths in miles.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Longest 15 named rivers and creeks in the San Antonio River Basin
SELECT GNIS_Name, LengthMiles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet')
ORDER BY LengthMiles DESC
LIMIT 15;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-creeks-rivers/sara-creeks-rivers.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS sequential feature identifier. |
| `GNIS_Name` | `string` | Geographic Names Information System (GNIS) official creek or river name (236 unique named waterways). |
| `Shape__Length` | `double` | Upstream ArcGIS feature length in `EPSG:2278` US survey feet. |
| `geometry` | `string` | Feature geometry (LineString, MultiLineString) stored in `EPSG:4326` (WGS84). |
| `LengthMiles` | `double` | Computed waterway length in statute miles (`EPSG:2278` length / 5,280). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Mapping San Antonio's iconic urban waterways (San Antonio River, Salado Creek, Leon Creek, Medina River, Cibolo Creek, Alazan Creek, San Pedro Creek, Olmos Creek) alongside trails, parks, and floodplains.
- Computing proximity from properties, schools, or storm outfalls to the nearest named creek or river.
- Visualizing full San Antonio River Basin drainage connectivity from Bexar County downstream toward the Guadalupe confluence.

## Application Limitations & Inappropriate Uses

- Derived from USGS NHD hydrography centerlines dissolved by `GNIS_Name` (one LineString/MultiLineString per named waterway); does not represent bankfull channel width, exact parcel boundary waterlines, or real-time streamflow.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84) covering the full SARA basin (`[-99.56, 28.43, -96.79, 29.96]`).
- `LengthMiles` was computed during ingestion in `EPSG:2278` (US survey feet divided by 5,280); `Shape__Length` is the upstream ArcGIS length in US survey feet.

## Official References & Provenance

- **Authoritative upstream source:** [SARA ArcGIS Online Creeks_and_Rivers FeatureServer Layer 0](https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/arcgis/rest/services/Creeks_and_Rivers/FeatureServer/0)
- **Producer:** [San Antonio River Authority (SARA)](https://www.sariverauthority.org/)
- **License:** `other` ([San Antonio River Authority Public GIS Services](https://www.sariverauthority.org/))
- [San Antonio River Authority (SARA)](https://www.sariverauthority.org/) — River basin stewardship, flood safety, and watershed management
- [USGS National Hydrography Dataset (NHD)](https://www.usgs.gov/national-hydrography/national-hydrography-dataset) — Federal hydrography base specification
