# Texas OAG Custodial Deaths Report (Bexar County, 2005–2025)

**[Open in data browser](https://210maps.com/#/public-safety/tx-oag-bexar-custodial-deaths/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Deduplicated statutory Texas Office of the Attorney General (OAG) Custodial Death Reports (Tex. Code Crim. Proc. Art. 49.18) for Bexar County (2005–2025), combining the official `data.texas.gov` Socrata registry (`ypvi-69jj`, deduplicated to latest version per `record_id`) with structured statutory attributes (`manner_of_death`, `means_of_death`, `type_of_custody`, `age`, `race`, `sex`, `location_city`, `location_zip`, `pre_existing_medical_condition`) from the Texas Justice Initiative OAG extract. All deceased individual personal names, dates of birth, and street addresses are omitted for PII hygiene.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/tx-oag-bexar-custodial-deaths.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, count(*) AS custodial_deaths,
       count(*) FILTER (WHERE manner_of_death = 'NATURAL CAUSES/ILLNESS') AS natural_causes,
       count(*) FILTER (WHERE manner_of_death = 'SUICIDE') AS suicide
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-custodial-deaths/tx-oag-bexar-custodial-deaths.parquet')
GROUP BY agency_name
ORDER BY custodial_deaths DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `record_id` | `string` | Official Texas Office of the Attorney General Custodial Death Report identifier (`cdr_cdr_name`). |
| `agency_name` | `string` | Reporting law enforcement or custodial agency name. |
| `county` | `string` | County of custodial death (`Bexar`, or death location county for Bexar-agency transfers). |
| `death_date` | `string` | Date of custodial death (`YYYY-MM-DD`, primary Parquet sort key). |
| `death_year` | `integer` | Calendar year of custodial death. |
| `report_date` | `string` | Date the agency filed the statutory Custodial Death Report with the Texas OAG (`YYYY-MM-DD`). |
| `manner_of_death` | `string` | Official manner of death classification (e.g., `NATURAL CAUSES`, `SUICIDE`, `JUSTIFIABLE HOMICIDE`, `ACCIDENTAL INJURY TO SELF`, `ALCOHOL/DRUG INTOXICATION`). |
| `means_of_death` | `string` | Reported means or mechanism of death (e.g., `FIREARM`, `HANGING, STRANGULATION, SUFFOCATION`, `NOT APPLICABLE`). |
| `type_of_custody` | `string` | Custody status at time of death (e.g., `COUNTY JAIL`, `POLICE CUSTODY (PRE-BOOKING)`, `PRISON`). |
| `custody_facility_type` | `string` | Specific facility category reported on the OAG form. |
| `age` | `integer` | Age of deceased individual at time of death in years (personal names and dates of birth omitted for privacy). |
| `race` | `string` | Reported race/ethnicity category of the deceased individual. |
| `sex` | `string` | Reported sex of the deceased individual. |
| `location_city` | `string` | City where the custodial death occurred or reporting agency city. |
| `location_zip` | `string` | 5-digit reporting agency ZIP code. |
| `death_location_type` | `string` | Category of location where death occurred (e.g., `HOSPITAL`, `LOCKUP/JAIL`, `CRIME/ARREST SCENE`). |
| `pre_existing_medical_condition` | `string` | Indicates whether death resulted from a pre-existing medical condition (`YES` / `NO`). |
| `who_caused_death` | `string` | Party recorded as causing death in homicide or accidental death reports. |
| `type_of_offense` | `string` | Category of alleged offense associated with custody/detention. |
| `days_from_custody_to_death` | `integer` | Elapsed days between initial custody/booking and death. |
| `version_number` | `integer` | Highest revision number from `data.texas.gov` Socrata dataset `ypvi-69jj` after deduplicating to the current version. |
| `source_match` | `string` | Provenance indicator showing whether the record matched both `data.texas.gov` (`ypvi-69jj`) and Texas Justice Initiative's OAG attribute extract. |

## Suggested Uses

- Analyzing multi-decade trends in Bexar County jail, pre-booking police custody, and state prison custodial deaths by agency, custody type, and manner of death.
- Supporting public-safety transparency, medical-care oversight, and comparative county accountability research.

## Application Limitations & Inappropriate Uses

- Covers statutory custodial deaths reported under Art. 49.18; a small number of recent `ypvi-69jj` filings not yet mirrored in the TJI attribute extract carry core Socrata agency/date fields with null detail columns (documented in `source_match`).
- Custodial death counts reflect raw reported deaths without adjusting for jail booking volumes, inmate-days, or arrest totals.

## Known Biases, Caveats & Data Preparation

- Deduplicated 1,204 raw Socrata revision rows in `ypvi-69jj` (`upper(county)='BEXAR'`) to unique `record_id` values keeping `current_version = 1` / highest `version_number`, and unioned with Bexar-agency/location records in TJI's cleaned OAG Custodial Death Report extract.
- For privacy and PII hygiene, deceased individual first, middle, and last names, dates of birth, and exact street addresses were strictly excluded.

## Official References & Provenance

- **Authoritative source page:** [https://data.texas.gov/dataset/Custodial-Deaths-Report/ypvi-69jj](https://data.texas.gov/dataset/Custodial-Deaths-Report/ypvi-69jj)
- **Producer:** [Texas Office of the Attorney General (enriched with Texas Justice Initiative)](https://www.texasattorneygeneral.gov/)
- **License / Terms:** `CC0-1.0` ([Public Domain (Texas Office of the Attorney General via data.texas.gov)](https://data.texas.gov/about))
