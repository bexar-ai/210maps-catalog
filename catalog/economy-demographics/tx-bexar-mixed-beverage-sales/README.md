# Texas Comptroller Mixed Beverage Gross Receipts (Bexar County)

**[Open in data browser](https://210maps.com/#/economy-demographics/tx-bexar-mixed-beverage-sales/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Monthly Mixed Beverage Gross Receipts tax filings for every permitted bar, restaurant, hotel, venue, and club in Bexar County, Texas (San Antonio plus all suburban Bexar municipalities, Texas Comptroller county code `015`) from `data.texas.gov` (`naix-2893`). Each row reports monthly liquor, wine, beer, cover charge, and total receipts in whole USD alongside establishment address, ZIP code, city-limits indicator, and TABC permit number.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet');
```

### Top Bexar County ZIP Codes by Mixed Beverage Receipts

```sql
INSTALL httpfs; LOAD httpfs;

SELECT location_zip,
       count(*) AS monthly_filings,
       sum(total_receipts) AS total_receipts_usd
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tx-bexar-mixed-beverage-sales/tx-bexar-mixed-beverage-sales.parquet')
WHERE obligation_end_date_yyyymmdd >= '2025-01-01'
GROUP BY location_zip
ORDER BY total_receipts_usd DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `taxpayer_number` | `string` | 11-digit Texas Comptroller taxpayer identification number. |
| `taxpayer_name` | `string` | Registered legal business entity name filing mixed beverage gross receipts. |
| `taxpayer_address` | `string` | Taxpayer business mailing street address. |
| `taxpayer_city` | `string` | Taxpayer mailing city. |
| `taxpayer_state` | `string` | Taxpayer mailing state abbreviation. |
| `taxpayer_zip` | `string` | Taxpayer mailing ZIP code. |
| `taxpayer_county` | `string` | Texas Comptroller county code of taxpayer headquarters. |
| `location_number` | `string` | Permitted outlet location sequence number under the taxpayer. |
| `location_name` | `string` | Doing-business-as (DBA) name of the bar, restaurant, hotel, or venue. |
| `location_address` | `string` | Physical street address of the permitted Bexar County establishment. |
| `location_city` | `string` | City of the permitted establishment (includes San Antonio plus all Bexar suburban municipalities). |
| `location_state` | `string` | State of the permitted establishment (`TX`). |
| `location_zip` | `string` | 5-digit ZIP code of the permitted establishment (primary Parquet sort key). |
| `location_county` | `string` | Texas Comptroller county code (`015` = Bexar County). |
| `inside_outside_city_limits_code_y_n` | `string` | Indicates whether the establishment is inside (`Y`) or outside (`N`) municipal city limits. |
| `tabc_permit_number` | `string` | Texas Alcoholic Beverage Commission (TABC) mixed beverage permit number. |
| `responsibility_begin_date_yyyymmdd` | `string` | Tax responsibility start date (`YYYY-MM-DDT00:00:00.000` or `YYYYMMDD`). |
| `responsibility_end_date_yyyymmdd` | `string` | Tax responsibility end date if closed/inactive (null if active). |
| `obligation_end_date_yyyymmdd` | `string` | Monthly reporting period end date (secondary Parquet sort key). |
| `liquor_receipts` | `integer` | Monthly gross receipts from distilled spirits / liquor sales in whole USD. |
| `wine_receipts` | `integer` | Monthly gross receipts from wine sales in whole USD. |
| `beer_receipts` | `integer` | Monthly gross receipts from beer / malt beverage sales in whole USD. |
| `cover_charge_receipts` | `integer` | Monthly gross receipts from cover charges in whole USD. |
| `total_receipts` | `integer` | Total monthly mixed beverage gross receipts (liquor + wine + beer + cover charges) in whole USD. |

## Suggested Uses

- Tracking monthly hospitality, tourism, and nightlife revenue trends by ZIP code, municipality, and corridor across Bexar County.
- Benchmarking downtown River Walk, Pearl, La Cantera, and suburban hospitality activity before and after major events or seasons.

## Application Limitations & Inappropriate Uses

- Covers only TABC-permitted mixed beverage establishments (liquor/wine/beer on-premise); excludes beer-and-wine-only retailers, food-only restaurants without mixed beverage permits, and off-premise package stores.
- Monthly figures reflect self-reported taxable gross receipts rounded to whole dollars and may include amended filings.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County via Texas Comptroller code `location_county='015'` (not Census FIPS `029`).
- Non-spatial tabular Parquet sorted by `(location_zip, obligation_end_date_yyyymmdd, location_name)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression for fast ZIP- and date-pruned HTTP range queries.

## Official References & Provenance

- **Authoritative source page:** [https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893](https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893)
- **Producer:** [Texas Comptroller of Public Accounts](https://comptroller.texas.gov/)
- **License / Terms:** `CC0-1.0` ([Public Domain (Texas Comptroller of Public Accounts)](https://data.texas.gov/about))
