# HUD Qualified Opportunity Zones (Bexar County)

**[Open in data browser](https://210maps.com/#/economy-demographics/hud-opportunity-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Official federal Qualified Opportunity Zone (QOZ) census tract boundaries designated in Bexar County, Texas under the 2017 Tax Cuts and Jobs Act (24 tracts), enriched with HUD Opportunity Zones 2.0 tract poverty rates, median family income (MFI), and CBSA income ratios.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-opportunity-zones/hud-opportunity-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID10` | `string` | 11-digit Census tract FIPS code (2010 tract vintage used for TCJA Opportunity Zone designation). |
| `STATE` | `string` | Two-digit state FIPS code (`48` for Texas). |
| `COUNTY` | `string` | Three-digit county FIPS code (`029` for Bexar County). |
| `TRACT` | `string` | Six-digit Census tract number. |
| `STUSAB` | `string` | Two-letter state postal abbreviation (`TX`). |
| `STATE_NAME` | `string` | Full state name (`Texas`). |
| `Rural` | `string` | HUD rural tract indicator (`Y` or `N`). |
| `poverty_rate_pct` | `double` | Tract poverty rate (%) joined from HUD Opportunity Zones 2.0 ACS metrics. |
| `median_family_income_usd` | `double` | Tract Median Family Income (USD) joined from HUD Opportunity Zones 2.0. |
| `cbsa_mfi_usd` | `integer` | San Antonio-New Braunfels CBSA Median Family Income benchmark (USD). |
| `mfi_ratio_pct` | `double` | Tract Median Family Income as a percentage of CBSA Median Family Income. |
| `eligible_lic` | `integer` | Low-Income Community (LIC) eligibility indicator from HUD OZ 2.0 (1=Eligible, 0=Not eligible). |
| `area_sq_miles` | `double` | Polygon area in square miles computed in Texas South Central State Plane (`EPSG:2278`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Screening parcels and commercial sites for federal Qualified Opportunity Fund (QOF) capital-gains tax incentive eligibility.
- Comparing QOZ poverty and median family income baselines against LIHTC housing, transit investments, and TIRZ districts.

## Application Limitations & Inappropriate Uses

- Federal QOZ boundaries are fixed to 2010 Census tract definitions (`GEOID10`) per statute; tract boundaries in 2020 Census datasets may differ slightly where tracts split.
- Designation indicates tax-incentive eligibility only and does not guarantee project approval or public subsidy.

## Known Biases, Caveats & Data Preparation

- Sourced from HUD `Opportunity_Zones/FeatureServer/13` (`STATE='48' AND COUNTY='029'`) and enriched 24/24 on `GEOID10` with HUD `Opportunity_Zones_2/FeatureServer/0` ACS metrics.

## Official References & Provenance

- **Authoritative source page:** [https://opportunityzones.hud.gov/](https://opportunityzones.hud.gov/)
- **Producer:** [U.S. Department of Housing and Urban Development (HUD)](https://www.hud.gov/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
