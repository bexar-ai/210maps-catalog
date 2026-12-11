# Texas OCA Bexar County Criminal Court Caseloads (2018–2026)

**[Open in data browser](https://210maps.com/#/public-safety/tx-oca-bexar-criminal-caseloads/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Nine-year time series (2018–2026) of Bexar County District (felony) and County (misdemeanor) criminal court dockets published by the Texas Office of Court Administration (OCA) on `data.texas.gov`. Combines annual calendar-year totals for 2018–2022 (`bxc4-y9ux`, 10 rows) with monthly docket activity from 2023 through 2026 (`hp5g-u8vi`, 86 rows), reporting pending cases at beginning and end of period, cases added, cases disposed, and derived court clearance rate (`clearance_rate_pct`) and net backlog change (`net_backlog_change`).

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/tx-oca-bexar-criminal-caseloads.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT court, period_start_date, pending_beginning, cases_added, cases_disposed, pending_end, clearance_rate_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oca-bexar-criminal-caseloads/tx-oca-bexar-criminal-caseloads.parquet')
WHERE period_granularity = 'monthly'
ORDER BY period_start_date DESC, court
LIMIT 12;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `period_granularity` | `string` | Reporting cadence (`annual` for CY 2018–2022 from `bxc4-y9ux`, `monthly` for CY 2023–2026 from `hp5g-u8vi`). |
| `court` | `string` | Court level (`District` for felony criminal courts, `County` for misdemeanor criminal courts, primary Parquet sort key). |
| `county` | `string` | Texas county (`Bexar`). |
| `year` | `integer` | Calendar year (2018–2026). |
| `month` | `integer` | Calendar month number (1–12 for monthly records; null for 2018–2022 annual summaries). |
| `period_start_date` | `string` | Start date of the reporting period (`YYYY-MM-DD`, secondary Parquet sort key). |
| `population` | `integer` | Bexar County population estimate published by Texas OCA. |
| `pending_beginning` | `integer` | Criminal cases pending on the docket at the start of the reporting period. |
| `cases_added` | `integer` | New criminal cases filed, reactivated, or otherwise added to the docket during the period. |
| `cases_disposed` | `integer` | Criminal cases disposed during the reporting period. |
| `pending_end` | `integer` | Criminal cases pending on the docket at the end of the reporting period. |
| `clearance_rate_pct` | `double` | Derived court clearance rate (`100 * cases_disposed / cases_added`; >100% indicates net backlog reduction). |
| `net_backlog_change` | `integer` | Derived change in pending docket (`pending_end - pending_beginning`). |

## Suggested Uses

- Monitoring Bexar County felony (District) and misdemeanor (County) court backlog growth, seasonal filing surges, and monthly disposition clearance rates.
- Correlating criminal court intake (`cases_added`) with countywide arrest trends (`tx-dps-bexar-crime-by-agency` and `tx-dps-bexar-cch-statutes`).

## Application Limitations & Inappropriate Uses

- Cadence changes from annual summaries (2018–2022, `period_granularity = 'annual'`) to monthly figures starting 2023 (`period_granularity = 'monthly'`); always filter or group by `period_granularity` when plotting rates.
- Excludes Justice of the Peace and Municipal Court Class C misdemeanor dockets.

## Known Biases, Caveats & Data Preparation

- Unified two official Texas OCA Socrata endpoints on `data.texas.gov`: `hp5g-u8vi` (monthly CY 2023–2026) and `bxc4-y9ux` (annual CY 2018–2022), filtered to `upper(county)='BEXAR'`.
- Derived `clearance_rate_pct` (`100 * cases_disposed / cases_added`) and `net_backlog_change` (`pending_end - pending_beginning`) for immediate docket-health analysis.

## Official References & Provenance

- **Authoritative source page:** [https://data.texas.gov/dataset/Criminal-Caseload-CY-2023-2026/hp5g-u8vi](https://data.texas.gov/dataset/Criminal-Caseload-CY-2023-2026/hp5g-u8vi)
- **Producer:** [Texas Office of Court Administration (OCA)](https://www.txcourts.gov/oca/)
- **License / Terms:** `other` ([Texas Public Government Data (Texas OCA via data.texas.gov)](https://data.texas.gov/about))
