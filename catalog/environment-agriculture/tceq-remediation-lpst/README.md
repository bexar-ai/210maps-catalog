# TCEQ Remediation Programs (VCP, IHWCA, IOP, MSD) & Leaking Petroleum Storage Tanks (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/tceq-remediation-lpst/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Unified Bexar County environmental remediation register combining 1,843 TCEQ Leaking Petroleum Storage Tank (LPST) cases (32 open without closure date) from `hedz-nn4q` and 2,373 TCEQ Remediation Division records (Voluntary Cleanup Program VCP, Industrial & Hazardous Waste Corrective Action IHWCA, Innocent Owner/Operator IOP, Municipal Setting Designations MSD, and LPST filings) from `bssc-pq4k` (4,216 total rows).

Published as a clean, sorted tabular ZSTD Parquet file (no synthetic/unverified geocoding) because neither authoritative Texas Open Data Portal Socrata table ships point coordinates, and TCEQ's legacy GIS MapServer timed out on direct REST queries. Preserves 100% of street addresses, ZIP codes, and TCEQ RN numbers for exact due-diligence lookups.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/tceq-remediation-lpst.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT source_dataset, program_area, case_status, count(*) AS records
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/tceq-remediation-lpst.parquet')
GROUP BY 1, 2, 3
ORDER BY records DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `source_dataset` | `string` | Originating TCEQ Open Data table (`lpst` from `hedz-nn4q`, or `remediation` from `bssc-pq4k`). |
| `program_area` | `string` | TCEQ regulatory program code (`LPST`, `VCP`, `IHWCA`, `IOP`, `MSD`, `SUPERFUND`, etc.). |
| `site_id` | `string` | LPST tracking ID (`lpst_id`) or TCEQ legal/site identifier (`lgl_ident_txt`). |
| `rn_number` | `string` | TCEQ Central Registry Regulated Entity Number (`RN...`, populated for LPST records). |
| `pst_registration` | `string` | Petroleum Storage Tank facility registration number (LPST records). |
| `site_name` | `string` | Facility or regulated entity name. |
| `site_address` | `string` | Street delivery address reported to TCEQ. |
| `site_location_desc` | `string` | Additional physical location description where provided. |
| `city` | `string` | City name within Bexar County. |
| `zip` | `string` | 5-digit ZIP code (populated for LPST records). |
| `county` | `string` | County name (`BEXAR`). |
| `event_date` | `string` | Reported leak date (LPST) or communication received/sent date (Remediation), `YYYY-MM-DD`. |
| `closure_or_doc_date` | `string` | LPST regulatory closure date or remediation document date, `YYYY-MM-DD`. |
| `case_status` | `string` | Normalized status (`Open` or `Closed` for LPST; `Remediation Filing` for Remediation Division records). |
| `comm_direction` | `string` | Correspondence direction (`INCOMING` / `OUTGOING`) for Remediation Division filings. |
| `comm_type` | `string` | Remediation filing/document category (e.g., `REQUEST FOR EXTENSION`, `AFFECTED PROPERTY ASSESSMENT REPORT`). |
| `tceq_region` | `string` | TCEQ administrative region (`REGION 13 - SAN ANTONIO`). |

## Suggested Uses

- Phase I Environmental Site Assessment (ESA) screening of Bexar County commercial addresses, ZIP codes, and TCEQ Regulated Entity Numbers (`rn_number`).
- Identifying open/unclosed Leaking Petroleum Storage Tank (`case_status = 'Open'`) cases by ZIP code across San Antonio.
- Tracking Voluntary Cleanup Program (VCP), Industrial & Hazardous Waste (IHWCA), and Municipal Setting Designation (MSD) activity.

## Application Limitations & Inappropriate Uses

- Tabular only (no geometry column) — street addresses are unstandardized upstream TCEQ strings and were intentionally NOT auto-geocoded to avoid misplacing contamination records on neighboring parcels.
- Remediation Division (`bssc-pq4k`) rows represent regulatory correspondence/filings per site, so a single active VCP/IHWCA site can appear in multiple rows across years.

## Known Biases, Caveats & Data Preparation

- Combines exact Bexar County slices: 1,843 LPST rows (`upper(county) = 'BEXAR'`) and 2,373 Remediation Division rows (`upper(cnty_name) = 'BEXAR'`).
- Sorted by `source_dataset`, `program_area`, `zip`, and `event_date` with `ROW_GROUP_SIZE=8192` for fast DuckDB predicate pushdown.

## Official References & Provenance

- **Authoritative upstream source:** [Texas Open Data Portal — TCEQ LPST (hedz-nn4q) & Remediation Division (bssc-pq4k)](https://data.texas.gov/dataset/Leaking-Petroleum-Storage-Tank-LPST-Database/hedz-nn4q)
- **Producer:** [Texas Commission on Environmental Quality (TCEQ)](https://www.tceq.texas.gov/remediation)
- **License:** `other` ([Texas Open Data Portal / Texas Public Information Act](https://data.texas.gov/))
- [TCEQ LPST Database (Texas Open Data Portal)](https://data.texas.gov/dataset/Leaking-Petroleum-Storage-Tank-LPST-Database/hedz-nn4q) — Live Socrata table hedz-nn4q
- [TCEQ Remediation Division Communications (Texas Open Data Portal)](https://data.texas.gov/dataset/Remediation-Division-Communications/bssc-pq4k) — Live Socrata table bssc-pq4k
