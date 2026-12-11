# AAMPO Regional Bicycle Level of Traffic Stress (LTS)

**[Open in data browser](https://210maps.com/#/transportation/aampo-bike-stress/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Regional roadway network scored for Bicycle Level of Traffic Stress (LTS) across Bexar County and the Alamo Area MPO region (`AAMPO_LTS`). Each road segment evaluates posted speed limit, number of lanes, traffic volume-to-capacity ratio, and dedicated bike lane credit to classify cycling comfort from low-stress (`Green`, `Comfortable`) to high-stress (`Confident`, `Strong`).

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-bike-stress/aampo-bike-stress.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `FID` | `integer` | ArcGIS internal sequential object identifier. |
| `POSTED_SPE` | `double` | Upstream field `POSTED_SPE` (`DOUBLE`); no separate upstream field definition published. |
| `SPEED` | `double` | Upstream field `SPEED` (`DOUBLE`); no separate upstream field definition published. |
| `LANES` | `double` | Upstream field `LANES` (`DOUBLE`); no separate upstream field definition published. |
| `COUNT2010` | `double` | Upstream field `COUNT2010` (`DOUBLE`); no separate upstream field definition published. |
| `VOL_VC10` | `double` | Upstream field `VOL_VC10` (`DOUBLE`); no separate upstream field definition published. |
| `STREET_NAM` | `string` | Upstream field `STREET_NAM` (`VARCHAR`); no separate upstream field definition published. |
| `LTS_SP` | `double` | Upstream field `LTS_SP` (`DOUBLE`); no separate upstream field definition published. |
| `Bike_Ln` | `string` | Upstream field `Bike_Ln` (`VARCHAR`); no separate upstream field definition published. |
| `SP_Score` | `double` | Upstream field `SP_Score` (`DOUBLE`); no separate upstream field definition published. |
| `Lane_Score` | `double` | Upstream field `Lane_Score` (`DOUBLE`); no separate upstream field definition published. |
| `VC_Score` | `double` | Upstream field `VC_Score` (`DOUBLE`); no separate upstream field definition published. |
| `BK_Credit` | `double` | Upstream field `BK_Credit` (`DOUBLE`); no separate upstream field definition published. |
| `LTS_Score` | `double` | Upstream field `LTS_Score` (`DOUBLE`); no separate upstream field definition published. |
| `LTS_Cat` | `string` | Upstream field `LTS_Cat` (`VARCHAR`); no separate upstream field definition published. |
| `Notes` | `string` | Upstream field `Notes` (`VARCHAR`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `CreationDate` | `integer` | Upstream field `CreationDate` (`BIGINT`); no separate upstream field definition published. |
| `Creator` | `string` | Upstream field `Creator` (`VARCHAR`); no separate upstream field definition published. |
| `EditDate` | `integer` | Upstream field `EditDate` (`BIGINT`); no separate upstream field definition published. |
| `Editor` | `string` | Upstream field `Editor` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (LINESTRING) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping low-stress bikeway connectivity islands and identifying high-stress arterial barriers separating neighborhoods from parks, schools, and greenway trails.
- Prioritizing protected bike-lane investments by overlaying high-stress segments (`Strong`) with pedestrian/cyclist severe crashes (`aampo-severe-crashes`).

## Application Limitations & Inappropriate Uses

- LTS scores reflect AAMPO model inputs (speed, lane count, volume, and baseline bike-lane credit) and may not capture recently constructed bike lanes, pavement defects, or temporary construction zones.
- Does not replace on-the-ground cycling route safety judgment.

## Known Biases, Caveats & Data Preparation

- Mirrored from AAMPO's `AAMPO_LTS/FeatureServer/0` and reprojected from Web Mercator (`EPSG:3857`) to WGS84 (`EPSG:4326`) for standard GeoParquet interoperability.

## Official References & Provenance

- **Authoritative source page:** [https://openmap-nexus-aampo.hub.arcgis.com/](https://openmap-nexus-aampo.hub.arcgis.com/)
- **Producer:** [Alamo Area Metropolitan Planning Organization (AAMPO)](https://www.alamoareampo.org/)
- **License / Terms:** `other` ([Alamo Area Metropolitan Planning Organization (AAMPO) Open Data](https://www.alamoareampo.org/))
