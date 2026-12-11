# FCC Bexar County Broadband Availability (BDC Dec 2025, H3-8)

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/fcc-bexar-broadband/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Aggregated FCC Broadband Data Collection (December 2025 release) terrestrial broadband availability summarized across 5,055 Uber H3 Resolution 8 hexagons covering Bexar County, Texas. Each hexagon reports total Broadband Serviceable Locations (BSLs), served (>=100/20 Mbps), underserved (>=25/3 and <100/20 Mbps), and unserved (<25/3 Mbps) counts overall and by technology (Fiber, Cable, Licensed Terrestrial Fixed Wireless, Copper), plus unique provider counts and 6-/12-month trend baselines.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/fcc-bexar-broadband/fcc-bexar-broadband.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID` | `string` | Uber H3 Resolution 8 hexagonal cell identifier covering the Bexar County area. |
| `TotalBSLs` | `integer` | Total Broadband Serviceable Locations (BSLs) in the H3-8 hexagon (FCC BDC December 2025). |
| `ServedBSLs` | `integer` | BSLs served with >=100 Mbps download and >=20 Mbps upload terrestrial broadband. |
| `UnderservedBSLs` | `integer` | BSLs with speeds >=25/3 Mbps but below 100/20 Mbps. |
| `UnservedBSLs` | `integer` | BSLs lacking >=25 Mbps download and >=3 Mbps upload terrestrial broadband. |
| `ServedBSLsFiber` | `integer` | BSLs served at >=100/20 Mbps via Fiber-to-the-Premises (FTTP). |
| `UnderservedBSLsFiber` | `integer` | BSLs underserved by Fiber-to-the-Premises. |
| `UnservedBSLsFiber` | `integer` | BSLs without >=25/3 Mbps Fiber-to-the-Premises availability. |
| `ServedBSLsCable` | `integer` | BSLs served at >=100/20 Mbps via coaxial Cable. |
| `UnderservedBSLsCable` | `integer` | BSLs underserved by coaxial Cable. |
| `UnservedBSLsCable` | `integer` | BSLs without >=25/3 Mbps coaxial Cable availability. |
| `ServedBSLsLTFW` | `integer` | BSLs served at >=100/20 Mbps via Licensed Terrestrial Fixed Wireless. |
| `UnderservedBSLsLTFW` | `integer` | BSLs underserved by Licensed Terrestrial Fixed Wireless. |
| `UnservedBSLsLTFW` | `integer` | BSLs without >=25/3 Mbps Licensed Terrestrial Fixed Wireless. |
| `ServedBSLsLBRTFW` | `integer` | BSLs served at >=100/20 Mbps via Licensed-by-Rule Terrestrial Fixed Wireless. |
| `ServedBSLsCopper` | `integer` | BSLs served at >=100/20 Mbps via Copper / DSL. |
| `ServedBSLs_6monthPrevious` | `double` | Served BSL count from the prior 6-month FCC BDC filing. |
| `UnderservedBSLs_6monthPrevious` | `double` | Underserved BSL count from the prior 6-month FCC BDC filing. |
| `UnservedBSLs_6monthPrevious` | `double` | Unserved BSL count from the prior 6-month FCC BDC filing. |
| `ServedBSLs_12monthPrevious` | `double` | Served BSL count from 12 months prior. |
| `UnderservedBSLs_12monthPrevious` | `double` | Underserved BSL count from 12 months prior. |
| `UnservedBSLs_12monthPrevious` | `double` | Unserved BSL count from 12 months prior. |
| `UniqueProviders` | `integer` | Count of unique terrestrial broadband providers reporting service in the hex (any technology). |
| `UniqueProvidersFiber` | `double` | Count of unique providers offering Fiber service in the hex. |
| `UniqueProvidersCable` | `double` | Count of unique providers offering Cable service in the hex. |
| `UniqueProvidersLTFW` | `double` | Count of unique providers offering Licensed Terrestrial Fixed Wireless in the hex. |
| `UniqueProvidersLBRTFW` | `double` | Count of unique providers offering Licensed-by-Rule Fixed Wireless in the hex. |
| `UniqueProvidersCopper` | `double` | Count of unique providers offering Copper / DSL service in the hex. |
| `served_pct` | `double` | Derived percentage of TotalBSLs served at >=100/20 Mbps (null where TotalBSLs = 0). |
| `fiber_pct` | `double` | Derived percentage of TotalBSLs served by Fiber at >=100/20 Mbps (null where TotalBSLs = 0). |
| `broadband_tier` | `string` | Derived service tier summarizing fiber coverage and underserved/unserved gaps per hex. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping fiber-to-the-premises coverage gaps, single-provider monopolies, and BEAD-eligible underserved/unserved hexagons across Bexar County.
- Cross-referencing broadband provider competition (`UniqueProviders`, `fiber_pct`) with housing cost burden, school locations, and Census demographics.

## Application Limitations & Inappropriate Uses

- Represents ISP-reported maximum advertised speeds aggregated to H3 Resolution 8 hexagons (~0.74 km^2), not measured end-user speed tests or household subscription rates.
- Raw CostQuest Broadband Serviceable Location Fabric address points are proprietary and excluded; only public FCC BDC hexagon aggregates are redistributed.

## Known Biases, Caveats & Data Preparation

- Sourced from the FCC / Esri PolicyMaps December 2025 BDC H3-8 FeatureServer (`FeatureServer/5`) clipped to the Bexar County WGS84 bounding box (`-98.81, 29.11, -98.11, 29.76`).
- Derived fields `served_pct`, `fiber_pct`, and `broadband_tier` are computed directly from `TotalBSLs`, `ServedBSLs`, `UnderservedBSLs`, `UnservedBSLs`, and `ServedBSLsFiber`.

## Official References & Provenance

- **Authoritative source page:** [https://broadbandmap.fcc.gov/home](https://broadbandmap.fcc.gov/home)
- **Producer:** [Federal Communications Commission (FCC)](https://broadbandmap.fcc.gov/)
- **License / Terms:** `other` ([Public FCC Broadband Data Collection Aggregates](https://broadbandmap.fcc.gov/about))
