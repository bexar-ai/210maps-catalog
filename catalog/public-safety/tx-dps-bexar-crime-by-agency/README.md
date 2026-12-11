# Texas DPS Crime in Texas by Agency (Bexar County, 2019–2025)

**[Open in data browser](https://210maps.com/#/public-safety/tx-dps-bexar-crime-by-agency/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Seven-year annual panel (2019–2025) of Texas Department of Public Safety (DPS) 'Crime in Texas' Crime by Jurisdiction statistics covering all Bexar County law enforcement agencies (39 agencies on the `BEXAR` tab in 2025) plus Bexar-straddling municipal agencies (`Schertz PD`, `Cibolo PD`, and `Lytle PD`, 42 total active agencies in 2025). Includes service population, Index Crime offense totals, crime rate per 100,000 residents, clearances, clearance percentage, arrests, months reported, offense category breakdowns (murder, rape, robbery, aggravated assault, burglary, larceny, auto theft, arson, human trafficking), and joined annual Family Violence, Sexual Assault, and Hate Crime incident totals.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/tx-dps-bexar-crime-by-agency.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, population, offenses, rate_per_100k, clearance_pct, family_violence_incidents
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-dps-bexar-crime-by-agency/tx-dps-bexar-crime-by-agency.parquet')
WHERE year = 2025 AND population > 0
ORDER BY rate_per_100k DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `year` | `integer` | Reporting calendar year (2019–2025). |
| `ori` | `string` | 9-character FBI/DPS Originating Agency Identifier (ORI). |
| `agency_name` | `string` | Canonical Texas DPS agency name (latest reported name per ORI, primary Parquet sort key). |
| `agency_name_raw` | `string` | Exact agency name as printed in that year's Texas DPS Crime by Jurisdiction workbook. |
| `county` | `string` | Primary Texas DPS reporting county (`Bexar`, plus Bexar-straddling `Guadalupe` [Schertz/Cibolo] and `Atascosa` [Lytle]). |
| `population` | `integer` | Jurisdiction resident population estimate used by Texas DPS (0 for non-municipal campus, ISD, transit, constable, and fire marshal agencies). |
| `offenses` | `integer` | Total Index Crime offenses reported by the agency for the calendar year. |
| `rate_per_100k` | `double` | Total Index Crime rate per 100,000 residents (null where population is 0). |
| `clearances` | `integer` | Total Index Crime offenses cleared by arrest or exceptional means. |
| `clearance_pct` | `double` | Percentage of reported Index Crime offenses cleared (`clearances / offenses * 100`). |
| `arrests` | `integer` | Total Index Crime arrests reported by the agency. |
| `months_reported` | `integer` | Number of calendar months (0–12) the agency submitted NIBRS/UCR data during the year. |
| `violent_offenses` | `integer` | Sum of violent Index offenses (`murder + rape + robbery + aggravated_assault`). |
| `property_offenses` | `integer` | Sum of property Index offenses (`burglary + larceny + auto_theft`). |
| `murder` | `integer` | Reported murder and non-negligent manslaughter offenses. |
| `rape` | `integer` | Reported rape / forcible sex offenses. |
| `robbery` | `integer` | Reported robbery offenses. |
| `aggravated_assault` | `integer` | Reported aggravated assault offenses. |
| `burglary` | `integer` | Reported burglary offenses. |
| `larceny` | `integer` | Reported larceny-theft offenses. |
| `auto_theft` | `integer` | Reported motor vehicle theft offenses. |
| `arson` | `integer` | Reported arson offenses (included in DPS Crime by Jurisdiction totals starting 2023; null 2019–2022). |
| `human_trafficking` | `integer` | Reported human trafficking offenses (included in DPS Crime by Jurisdiction totals starting 2023; null 2019–2022). |
| `family_violence_incidents` | `integer` | Annual family violence incidents joined from the corresponding Texas DPS Family Violence tab (null if agency had 0 or did not appear on tab). |
| `sexual_assault_incidents` | `integer` | Annual sexual assault incidents joined from the corresponding Texas DPS Sexual Assault tab (null if agency had 0 or did not appear on tab). |
| `hate_crime_incidents` | `integer` | Annual hate crime incidents joined from the corresponding Texas DPS Hate Crime tab (null if agency had 0 or did not appear on tab). |

## Suggested Uses

- Tracking 2019–2025 crime rate, clearance rate, and family violence trends across San Antonio PD, Bexar County Sheriff's Office, all 25 reporting suburban municipal PDs, ISD PDs, university PDs, and VIA Metro Transit PD.
- Comparing suburban crime volume and clearance effectiveness alongside TCOLE motor vehicle stop reports (`tcole-bexar-traffic-stops`).

## Application Limitations & Inappropriate Uses

- Non-municipal agencies (ISD PDs, university/college PDs, transit, constables, fire marshals) carry `population = 0` and null `rate_per_100k` per FBI/DPS convention.
- Beginning in 2023, Texas DPS added `arson` and `human_trafficking` columns to the Index Crime total; partial-year NIBRS onboarding agencies (`months_reported < 12`) are not directly comparable to full 12-month reporters.

## Known Biases, Caveats & Data Preparation

- Compiled from all 7 official Texas DPS annual Crime by Jurisdiction workbooks (2019–2025), extracting every agency on the `BEXAR` tab plus `SCHERTZ PD` and `CIBOLO PD` (`GUADALUPE` tab) and `LYTLE PD` (`ATASCOSA` tab).
- Joined agency-level `family_violence_incidents`, `sexual_assault_incidents`, and `hate_crime_incidents` from each annual workbook's specialty tabs with 100% name normalization across all 7 years.

## Official References & Provenance

- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/crime-texas](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **Producer:** [Texas Department of Public Safety (Crime Records Division)](https://www.dps.texas.gov/)
- **License / Terms:** `other` ([Texas Public Government Statistical Data (Texas DPS)](https://www.dps.texas.gov/section/crime-records/crime-texas))
