# HUD CHAS Housing Cost Burden by Census Tract (Bexar County)

**[Open in data browser](https://210maps.com/#/economy-demographics/hud-chas-housing-burden/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

HUD Comprehensive Housing Affordability Strategy (CHAS) 5-year ACS custom tabulations across all 375 Bexar County Census tracts. Measures housing cost burden (>30% of household income) and severe cost burden (>50% of income) broken down by HUD Area Median Family Income (HAMFI) brackets (<=30%, <=50%, <=80%, <=100%), tenure (renter vs. owner), HUD housing problems, and affordable-and-available housing stock.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/hud-chas-housing-burden/hud-chas-housing-burden.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID` | `string` | 11-digit Census tract FIPS code (`48029...`). |
| `NAME` | `string` | Census tract label (e.g., `Census Tract 1918.14`). |
| `STATE` | `string` | Two-digit state FIPS code (`48`). |
| `COUNTY` | `string` | Three-digit county FIPS code (`029`). |
| `CNTY_FIPS` | `string` | Five-digit state+county FIPS code (`48029`). |
| `total_households` | `integer` | Total occupied households in tract (HUD CHAS `T2_EST1`). |
| `owner_households` | `integer` | Owner-occupied households in tract (HUD CHAS `T8_EST2`). |
| `renter_households` | `integer` | Renter-occupied households in tract (HUD CHAS `T8_EST68`). |
| `T8_CB` | `integer` | Households paying >30% of income toward housing costs (cost-burdened). |
| `T8_CB_PCT` | `double` | Percentage of all households paying >30% of income toward housing costs. |
| `T8_CB50` | `integer` | Households paying >50% of income toward housing costs (severely cost-burdened). |
| `T8_CB50_PCT` | `double` | Percentage of all households paying >50% of income toward housing costs. |
| `T8_LE30` | `integer` | Extremely low-income households (<=30% HUD Area Median Family Income, HAMFI). |
| `T8_LE30_PCT` | `double` | Share (%) of households at <=30% HAMFI. |
| `T8_LE30_CB` | `integer` | Extremely low-income (<=30% HAMFI) households paying >30% of income on housing. |
| `T8_LE30_CB_PCT` | `double` | Share (%) of <=30% HAMFI households that are cost-burdened (>30%). |
| `T8_LE30_CB50` | `integer` | Extremely low-income (<=30% HAMFI) households paying >50% of income on housing. |
| `T8_LE30_CB50_PCT` | `double` | Share (%) of <=30% HAMFI households that are severely cost-burdened (>50%). |
| `T8_LE30_CB_O` | `integer` | Owner-occupied <=30% HAMFI households with >30% housing cost burden. |
| `T8_LE30_CB_R` | `integer` | Renter-occupied <=30% HAMFI households with >30% housing cost burden. |
| `T8_LE50` | `integer` | Very low-income households (<=50% HAMFI). |
| `T8_LE50_PCT` | `double` | Share (%) of households at <=50% HAMFI. |
| `T8_LE50_CB` | `integer` | Households at <=50% HAMFI paying >30% of income on housing. |
| `T8_LE50_CB_PCT` | `double` | Share (%) of <=50% HAMFI households that are cost-burdened (>30%). |
| `T8_LE50_CB50` | `integer` | Households at <=50% HAMFI paying >50% of income on housing. |
| `T8_LE50_CB50_PCT` | `double` | Share (%) of <=50% HAMFI households that are severely cost-burdened (>50%). |
| `T8_LE80` | `integer` | Low-income households (<=80% HAMFI). |
| `T8_LE80_PCT` | `double` | Share (%) of households at <=80% HAMFI. |
| `T8_LE80_CB` | `integer` | Households at <=80% HAMFI paying >30% of income on housing. |
| `T8_LE80_CB_PCT` | `double` | Share (%) of <=80% HAMFI households that are cost-burdened (>30%). |
| `T8_LE80_CB50` | `integer` | Households at <=80% HAMFI paying >50% of income on housing. |
| `T8_LE80_CB50_PCT` | `double` | Share (%) of <=80% HAMFI households that are severely cost-burdened (>50%). |
| `T8_LE100` | `integer` | Households at or below 100% HAMFI. |
| `T8_LE100_PCT` | `double` | Share (%) of households at <=100% HAMFI. |
| `T1_HP` | `integer` | Households experiencing at least 1 of 4 HUD housing problems (incomplete kitchen/plumbing, overcrowding, or >30% cost burden). |
| `T1_HP_PCT` | `double` | Percentage of all households experiencing at least 1 of 4 HUD housing problems. |
| `T2_HP2` | `integer` | Households experiencing at least 1 of 4 severe HUD housing problems (severe overcrowding or >50% cost burden). |
| `T2_HP2_PCT` | `double` | Percentage of all households experiencing severe housing problems. |
| `RENT_DENOM` | `integer` | Total occupied rental units denominator for HUD affordability calculations. |
| `OWN_DENOM` | `integer` | Total owner-occupied units denominator for HUD affordability calculations. |
| `AFF_AVAIL_30_R` | `integer` | Rental units both affordable and available to <=30% HAMFI renters. |
| `AFF_AVAIL_30_R_PCT` | `double` | Share (%) of rental stock affordable and available to <=30% HAMFI renters. |
| `AFF_AVAIL_50_R` | `integer` | Rental units affordable and available to <=50% HAMFI renters. |
| `AFF_AVAIL_50_R_PCT` | `double` | Share (%) of rental stock affordable and available to <=50% HAMFI renters. |
| `AFF_AVAIL_80_R` | `integer` | Rental units affordable and available to <=80% HAMFI renters. |
| `AFF_AVAIL_80_R_PCT` | `double` | Share (%) of rental stock affordable and available to <=80% HAMFI renters. |
| `AFF_AVAIL_50_O` | `integer` | Owner units affordable and available to <=50% HAMFI households. |
| `AFF_AVAIL_50_O_PCT` | `double` | Share (%) of owner stock affordable and available to <=50% HAMFI households. |
| `AFF_AVAIL_80_O` | `integer` | Owner units affordable and available to <=80% HAMFI households. |
| `AFF_AVAIL_80_O_PCT` | `double` | Share (%) of owner stock affordable and available to <=80% HAMFI households. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Identifying neighborhoods with severe housing cost burden (`T8_CB50_PCT`) and extremely low-income rental supply shortages (`AFF_AVAIL_30_R_PCT`).
- Supporting Consolidated Plan, anti-displacement, and affordable housing siting analysis across Bexar County.

## Application Limitations & Inappropriate Uses

- Derived from 5-year ACS sample estimates; tract-level counts are rounded to the nearest 5 by HUD and carry sampling margins of error.
- Aggregate tract indicators cannot be used to infer individual household financial distress.

## Known Biases, Caveats & Data Preparation

- Sourced from HUD `ACS_5YR_ESTIMATES_CHAS_TRACT/FeatureServer/1` (`GEOID LIKE '48029%'`) and curated to the 50 headline cost-burden, HAMFI, housing-problem, and affordability columns with full human-readable documentation.

## Official References & Provenance

- **Authoritative source page:** [https://www.huduser.gov/portal/datasets/cp.html](https://www.huduser.gov/portal/datasets/cp.html)
- **Producer:** [U.S. Department of Housing and Urban Development (HUD)](https://www.huduser.gov/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
