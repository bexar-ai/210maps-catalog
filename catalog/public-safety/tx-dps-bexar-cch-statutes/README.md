# Texas DPS CCH Bexar County Arrests & Convictions by Penal Code Statute (2023–2025)

**[Open in data browser](https://210maps.com/#/public-safety/tx-dps-bexar-cch-statutes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified Bexar County table of Texas Department of Public Safety Computerized Criminal History (CCH) annual arrest and conviction counts broken down by exact Texas statutory code, citation, and offense description for 2023–2025, split by Adult and Juvenile totals. Combines Texas DPS `aareststatscnty26.xlsx` (`record_type = 'arrest'`, 857 Bexar statute rows) and `convstatscnty26.xlsx` (`record_type = 'conviction'`, 525 Bexar statute rows) as of January 2026.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/tx-dps-bexar-cch-statutes.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT record_type, statute, citation, offense_description, total_2025, total_3yr
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-cch-statutes/tx-dps-bexar-cch-statutes.parquet')
WHERE record_type = 'arrest'
ORDER BY total_2025 DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `record_type` | `string` | Criminal history event type (`arrest` or `conviction`, primary Parquet sort key). |
| `county` | `string` | Texas county (`Bexar`). |
| `statute` | `string` | Texas statutory code abbreviation (e.g., `PC` for Penal Code, `HSC` for Health & Safety Code, `TC` for Transportation Code). |
| `citation` | `string` | Exact statutory section and subsection citation (e.g., `22.01(a)(1)`). |
| `offense_code` | `string` | 8-digit Texas DPS Computerized Criminal History (CCH) offense code. |
| `offense_description` | `string` | Official Texas DPS statute offense description. |
| `adult_2023` | `integer` | 2023 adult arrest or conviction count in Bexar County. |
| `juvenile_2023` | `integer` | 2023 juvenile arrest or conviction count in Bexar County. |
| `total_2023` | `integer` | 2023 combined adult + juvenile count. |
| `adult_2024` | `integer` | 2024 adult arrest or conviction count in Bexar County. |
| `juvenile_2024` | `integer` | 2024 juvenile arrest or conviction count in Bexar County. |
| `total_2024` | `integer` | 2024 combined adult + juvenile count. |
| `adult_2025` | `integer` | 2025 adult arrest or conviction count in Bexar County. |
| `juvenile_2025` | `integer` | 2025 juvenile arrest or conviction count in Bexar County. |
| `total_2025` | `integer` | 2025 combined adult + juvenile count. |
| `total_3yr` | `integer` | 3-year combined Bexar County total across 2023–2025. |

## Suggested Uses

- Ranking the most frequent Texas Penal Code, Health & Safety Code, and Transportation Code arrest and conviction statutes in Bexar County across adult and juvenile populations.
- Comparing arrest-to-conviction statute patterns alongside Bexar County criminal court caseloads (`tx-oca-bexar-criminal-caseloads`).

## Application Limitations & Inappropriate Uses

- CCH counts reflect Class B misdemeanor and above fingerprintable offenses reported to Texas DPS and do not include Class C fine-only citations.
- Convictions recorded in a given calendar year may arise from arrests filed in earlier years, so same-year arrest-to-conviction ratios are approximate.

## Known Biases, Caveats & Data Preparation

- Extracted all `County = 'BEXAR'` rows from Texas DPS 2026 CCH summary workbooks (`aareststatscnty26.xlsx` and `convstatscnty26.xlsx`, covering calendar years 2023–2025 as of 2026-01-13).
- Parsed the trailing 8-digit DPS offense code into `offense_code` and added annual and 3-year adult+juvenile totals (`total_2023`, `total_2024`, `total_2025`, `total_3yr`).

## Official References & Provenance

- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/criminal-history-statistics](https://www.dps.texas.gov/section/crime-records/criminal-history-statistics)
- **Producer:** [Texas Department of Public Safety (Crime Records Division)](https://www.dps.texas.gov/)
- **License / Terms:** `other` ([Texas Public Government Statistical Data (Texas DPS CCH)](https://www.dps.texas.gov/section/crime-records/criminal-history-statistics))
