# HUD Small Area Fair Market Rents by ZIP (Bexar County)

**[Open in data browser](https://210maps.com/#/economy-demographics/hud-fair-market-rents/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

HUD Small Area Fair Market Rents (SAFMRs) and 90%/110% Housing Choice Voucher payment standard bands by ZIP Code Tabulation Area (ZCTA) for Bexar County, Texas (all 61 `782xx` ZIPs plus 22 suburban/outer Bexar-intersecting ZCTAs in `METRO41700M41700`). Covers efficiency (0BR) through 4-bedroom monthly gross rent benchmarks.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-fair-market-rents/hud-fair-market-rents.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID` | `string` | 5-digit ZCTA geographic identifier. |
| `ZIP` | `integer` | 5-digit USPS ZIP code for HUD Small Area Fair Market Rent assignment. |
| `ZCTA5` | `string` | 5-digit Census ZIP Code Tabulation Area code. |
| `Metro_Name` | `string` | HUD metropolitan area name (`San Antonio-New Braunfels, TX HUD Metro FMR Area`). |
| `HUD_CODE` | `string` | HUD FMR metropolitan area identifier (`METRO41700M41700`). |
| `Year_Designated` | `integer` | Fiscal year the metro area was designated as a mandatory SAFMR area. |
| `POP100` | `integer` | Decennial Census population count in the ZCTA. |
| `HU100` | `integer` | Decennial Census housing unit count in the ZCTA. |
| `SAFMR_0BR` | `integer` | HUD Small Area Fair Market Rent for an efficiency / studio (0-bedroom) unit in USD/month. |
| `SAFMR_0BR_90PS` | `integer` | 90% Housing Choice Voucher payment standard floor for 0-bedroom units (USD/month). |
| `SAFMR_0BR_110PS` | `integer` | 110% Housing Choice Voucher payment standard ceiling for 0-bedroom units (USD/month). |
| `SAFMR_1BR` | `integer` | HUD Small Area Fair Market Rent for a 1-bedroom unit in USD/month. |
| `SAFMR_1BR_90PS` | `integer` | 90% payment standard floor for 1-bedroom units (USD/month). |
| `SAFMR_1BR_110PS` | `integer` | 110% payment standard ceiling for 1-bedroom units (USD/month). |
| `SAFMR_2BR` | `integer` | HUD Small Area Fair Market Rent for a 2-bedroom unit in USD/month. |
| `SAFMR_2BR_90PS` | `integer` | 90% payment standard floor for 2-bedroom units (USD/month). |
| `SAFMR_2BR_110PS` | `integer` | 110% payment standard ceiling for 2-bedroom units (USD/month). |
| `SAFMR_3BR` | `integer` | HUD Small Area Fair Market Rent for a 3-bedroom unit in USD/month. |
| `SAFMR_3BR_90PS` | `integer` | 90% payment standard floor for 3-bedroom units (USD/month). |
| `SAFMR_3BR_110PS` | `integer` | 110% payment standard ceiling for 3-bedroom units (USD/month). |
| `SAFMR_4BR` | `integer` | HUD Small Area Fair Market Rent for a 4-bedroom unit in USD/month. |
| `SAFMR_4BR_90PS` | `integer` | 90% payment standard floor for 4-bedroom units (USD/month). |
| `SAFMR_4BR_110PS` | `integer` | 110% payment standard ceiling for 4-bedroom units (USD/month). |
| `AREALAND` | `integer` | ZCTA land area in square meters. |
| `AREAWATER` | `integer` | ZCTA water area in square meters. |
| `zip_prefix_group` | `string` | Grouping distinguishing `782xx` core ZIPs from outer/suburban Bexar-intersecting ZCTAs (`780xx`/`781xx`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Benchmarking Housing Choice Voucher (Section 8) payment standards and submarket rent gradients across San Antonio and Bexar County ZIP codes.
- Comparing ZIP-level rent ceilings (`SAFMR_2BR`) with tract housing cost burden and LIHTC locations.

## Application Limitations & Inappropriate Uses

- SAFMRs represent HUD's 40th-percentile gross rent benchmark (rent plus tenant-paid utilities), not real-time apartment asking rents.
- ZCTA polygons approximate USPS ZIP delivery routes and extend slightly beyond Bexar County lines for peripheral ZIP codes.

## Known Biases, Caveats & Data Preparation

- Sourced from HUD Open Data `SAFMR_Year/FeatureServer/2` filtered to `HUD_CODE='METRO41700M41700'` intersecting Bexar County (plus all `782xx` ZCTAs).

## Official References & Provenance

- **Authoritative source page:** [https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html](https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html)
- **Producer:** [U.S. Department of Housing and Urban Development (HUD)](https://www.huduser.gov/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
