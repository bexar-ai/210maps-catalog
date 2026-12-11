# Bexar County ESD & Suburban Municipal Fire Stations

**[Open in data browser](https://210maps.com/#/public-safety/bexar-esd-fire-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Point locations for 56 Emergency Services District (ESD) and suburban municipal fire stations serving unincorporated Bexar County and suburban enclave cities outside the San Antonio Fire Department (SAFD) service footprint.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-esd-fire-stations/bexar-esd-fire-stations.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-esd-fire-stations/bexar-esd-fire-stations.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-esd-fire-stations/bexar-esd-fire-stations.parquet') d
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
| `ADDRESS` | `string` | Street address of the fire station. |
| `NAME` | `string` | Fire station name or number. |
| `TYPE` | `string` | Operating Emergency Services District (ESD) or suburban municipal fire department. |
| `agency_type` | `string` | Derived agency category (`Emergency Services District (ESD)` vs `Suburban Municipal Fire Department`). |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Measuring fire station proximity and drive-time coverage across unincorporated Bexar County ESDs and suburban municipalities.
- Pairing with `bexar-emergency-service-districts` legal boundaries and CoSA SAFD fire stations for countywide emergency-response mapping.

## Application Limitations & Inappropriate Uses

- Covers Bexar County ESD and suburban municipal stations (`Bexar_And_Local_Municipalities_Fire_Stations`); City of San Antonio SAFD stations are published in a separate CoSA collection.
- Some records may reflect legacy or relocated station numbers as maintained in Bexar County's FeatureServer.

## Known Biases, Caveats & Data Preparation

- Mirrored from Bexar County GIS (`Bexar_And_Local_Municipalities_Fire_Stations/FeatureServer/1`) in native `EPSG:2278`.
- Derived `agency_type` distinguishes Emergency Services Districts (`ESD`) from suburban municipal fire departments.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County Office of Emergency Management / Bexar County GIS](https://www.bexar.org/694/Emergency-Management)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
