# FBI Law Enforcement Employees & Police Staffing — Bexar County Agencies (1960–2025)

**[Open in data browser](https://210maps.com/#/public-safety/fbi-bexar-police-staffing/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for sort keys, spatial join conventions, upstream quirks, and runnable DuckDB recipes.

## Overview

66-year annual panel (1960–2025) of sworn police officers, civilian personnel, total law enforcement employees, agency-served population, and officers per 1,000 residents from the FBI Crime Data Explorer Law Enforcement Employees (`lee_1960_2025.csv`) dataset, filtered to all 42 verified Bexar County and Bexar-straddling ORIs.

Published by the Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer) as a U.S. Federal Government work in the public domain (`17 U.S.C. § 105`). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count, count(DISTINCT ori) AS agencies
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet');
```

### Compare 2025 Sworn Officers, Civilians & Officers per 1,000 Residents Across Bexar Agencies

```sql
INSTALL httpfs; LOAD httpfs;

SELECT municipality,
       agency_name,
       population,
       officer_ct,
       civilian_ct,
       total_employees_ct,
       officers_per_1k,
       total_employees_per_1k
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-police-staffing/fbi-bexar-police-staffing.parquet')
WHERE data_year = 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
ORDER BY officers_per_1k DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ori` | `string` | 9-character FBI Originating Agency Identifier (ORI) for the Bexar County or straddling-county agency (primary Parquet sort key). |
| `agency_name` | `string` | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `string` | FBI agency classification (`City`, `County`, `University or College`, or `Other`). |
| `municipality` | `string` | Normalized Bexar-area municipality, unincorporated county (`Unincorporated Bexar County`), or school district label. |
| `counties` | `string` | Comma-separated Texas county name(s) served by the agency. |
| `straddles_county_line` | `boolean` | Boolean flag indicating whether the agency jurisdiction straddles Bexar County and an adjacent county. |
| `data_year` | `integer` | Annual reporting year (1960–2025; FBI annual staffing census taken as of October 31 each year; secondary Parquet sort key). |
| `population_group_desc` | `string` | FBI population-size stratum description for the agency in `data_year`. |
| `population` | `integer` | FBI-estimated resident population served by the agency in `data_year` (0 for campus, ISD, and transit agencies without resident populations). |
| `male_officer_ct` | `integer` | Count of full-time male sworn law enforcement officers. |
| `male_civilian_ct` | `integer` | Count of full-time male civilian law enforcement employees (corrected from upstream `male_cilvilian_ct`). |
| `male_total_ct` | `integer` | Total full-time male law enforcement employees (`male_officer_ct + male_civilian_ct`). |
| `female_officer_ct` | `integer` | Count of full-time female sworn law enforcement officers. |
| `female_civilian_ct` | `integer` | Count of full-time female civilian law enforcement employees (corrected from upstream `female_cilvilian_ct`). |
| `female_total_ct` | `integer` | Total full-time female law enforcement employees (`female_officer_ct + female_civilian_ct`). |
| `officer_ct` | `integer` | Total full-time sworn law enforcement officers (`male_officer_ct + female_officer_ct`). |
| `civilian_ct` | `integer` | Total full-time civilian law enforcement employees (`male_civilian_ct + female_civilian_ct`). |
| `total_employees_ct` | `integer` | Total full-time law enforcement employees (`officer_ct + civilian_ct`). |
| `officers_per_1k` | `double` | Computed sworn officers per 1,000 served residents (`ROUND(officer_ct * 1000.0 / NULLIF(population, 0), 3)`), null when `population = 0`. |
| `total_employees_per_1k` | `double` | Upstream FBI total police employees (sworn + civilian) per 1,000 served residents (`pe_ct_per_1000`). |

## Suggested Uses

- Benchmarking sworn officer staffing ratios (`officers_per_1k`) and civilian-to-sworn ratios across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO, and SAPD.
- Tracking 65-year growth trajectories of Bexar County suburban police departments alongside population growth from 1960 to 2025.
- Joining on `(ori, data_year)` with `fbi-nibrs-bexar-incidents` to compute per-capita crime rates and incidents per sworn officer.

## Application Limitations & Inappropriate Uses

- County sheriff offices such as BCSO include detention/jail deputies and large civilian staffs in `civilian_ct` and `total_employees_ct`, and their `population` reflects unincorporated Bexar County; compare `officers_per_1k` cautiously between sheriff offices and municipal PDs.
- University, school district (ISD), and transit police agencies report `population = 0`, so `officers_per_1k` is null for those agencies.
- Counts represent full-time employees as of October 31 each year and exclude part-time or reserve officers.

## Known Biases, Caveats & Data Preparation

- Filtered from FBI CDE `additional-datasets/law-enforcement/lee_1960_2025.csv` to the 42 verified Bexar ORIs (41 agencies present from 1960–2025; Saint Hedwig PD joined NIBRS in 2026 and has no LEE rows through 2025).
- Upstream column typos `male_cilvilian_ct` and `female_cilvilian_ct` were normalized to `male_civilian_ct` and `female_civilian_ct`, and `officers_per_1k` was computed explicitly alongside upstream `total_employees_per_1k` (`pe_ct_per_1000`).
- Non-spatial tabular Parquet sorted by `(ori, data_year)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Official References & Provenance

- **Authoritative source portal:** [FBI Crime Data Explorer Downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **License / Terms:** `CC0-1.0` — U.S. Federal Government Public Domain ([17 U.S.C. § 105](https://www.usa.gov/government-copyright))
- **Hosting:** [Source Cooperative](https://source.coop/isaaccorley/210maps)
