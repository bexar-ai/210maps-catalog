# FBI NIBRS Arrestee Records — All 42 Bexar County Agencies (2018–2025)

**[Open in data browser](https://210maps.com/#/public-safety/fbi-nibrs-bexar-arrests/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for sort keys, spatial join conventions, upstream quirks, and runnable DuckDB recipes.

## Overview

Incident-linked FBI NIBRS Group A and Group B arrestee records from annual Texas statewide extracts (2018–2025), filtered to all 42 verified Bexar County and Bexar-straddling law enforcement ORIs. Includes decoded arrest type (On View, Summoned/Cited, Taken Into Custody), offense classification, arrestee age, sex, race, ethnicity, residency indicator, and weapon at arrest across SAPD, BCSO, suburban municipal police departments, ISD PDs, and university PDs.

Published by the Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer) as a U.S. Federal Government work in the public domain (`17 U.S.C. § 105`). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count, count(DISTINCT ori) AS agencies
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet');
```

### Compare Arrest Volume & Arrest Types Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (2021–2025)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT municipality,
       agency_name,
       count(*) AS total_arrests,
       sum(CASE WHEN arrest_type = 'On View' THEN 1 ELSE 0 END) AS on_view,
       sum(CASE WHEN arrest_type = 'Taken INTO Custody' THEN 1 ELSE 0 END) AS custody,
       sum(CASE WHEN arrest_type = 'Summoned / Cited' THEN 1 ELSE 0 END) AS cited,
       round(avg(age_num), 1) AS mean_age
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-arrests/fbi-nibrs-bexar-arrests.parquet')
WHERE year BETWEEN 2021 AND 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY total_arrests DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ori` | `string` | 9-character FBI Originating Agency Identifier (ORI) for the arresting Bexar County or straddling-county agency (primary Parquet sort key). |
| `agency_name` | `string` | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `string` | FBI agency classification (`City`, `County`, `University or College`, or `Other`). |
| `municipality` | `string` | Normalized Bexar-area municipality, unincorporated county (`Unincorporated Bexar County`), or school district label. |
| `counties` | `string` | Comma-separated Texas county name(s) served by the agency. |
| `straddles_county_line` | `boolean` | Boolean flag indicating whether the agency jurisdiction straddles Bexar County and an adjacent county. |
| `arrestee_id` | `integer` | Unique FBI NIBRS arrestee record identifier. |
| `incident_id` | `integer` | FBI NIBRS incident identifier linking this arrestee back to `fbi-nibrs-bexar-incidents`. |
| `arrest_date` | `datetime` | Calendar date of arrest (`YYYY-MM-DD`, secondary Parquet sort key; late arrests for Dec 2025 incidents may carry early-2026 arrest dates). |
| `year` | `integer` | Calendar year extracted from `arrest_date`. |
| `month` | `integer` | Calendar month (1–12) extracted from `arrest_date`. |
| `arrest_group` | `string` | NIBRS offense group for the arrest offense: `'A'` (Group A incident-linked arrest) or `'B'` (Group B incident-linked arrest). |
| `arrest_type` | `string` | Decoded FBI arrest type (`On View`, `Summoned / Cited`, or `Taken INTO Custody`). |
| `offense_code` | `string` | Standard 3-character FBI NIBRS offense code for the arrest charge. |
| `offense_name` | `string` | Decoded FBI NIBRS offense description for the arrest charge. |
| `offense_category` | `string` | Decoded FBI NIBRS offense category (e.g., `Drug/Narcotic Offenses`, `Assault Offenses`, `Larceny/Theft Offenses`). |
| `crime_against` | `string` | NIBRS target classification (`Person`, `Property`, `Society`, or `Not a Crime`). |
| `age_num` | `integer` | Arrestee age in years at time of arrest, or null when reported as non-numeric/unknown. |
| `sex_code` | `string` | Arrestee sex code (`M` Male, `F` Female, `U` Unknown). |
| `race_desc` | `string` | Decoded FBI arrestee race description (`White`, `Black or African American`, `Asian`, `American Indian or Alaska Native`, `Native Hawaiian or Other Pacific Islander`, `Unknown`). |
| `ethnicity_desc` | `string` | Decoded FBI arrestee ethnicity description (`Hispanic or Latino`, `Not Hispanic or Latino`, `Unknown`). |
| `resident_code` | `string` | Jurisdiction residency status code (`R` Resident, `N` Nonresident, `U` Unknown). |
| `weapon_types` | `string` | Semicolon-delimited list of decoded weapons possessed by the arrestee at time of arrest (e.g., `Unarmed`, `Handgun`), or null when unreported. |

## Suggested Uses

- Comparing arrest volume, arrest type (On View vs. Summoned/Cited vs. Taken Into Custody), and top arrest charges across SAPD, BCSO, and Bexar suburban municipal police departments.
- Joining on `incident_id` with `fbi-nibrs-bexar-incidents` to measure incident-to-arrest clearance rates by offense category and municipality.
- Evaluating demographic and residency profiles of arrestees across suburban corridors and municipal jurisdictions.

## Application Limitations & Inappropriate Uses

- Standalone Group B arrest tables in upstream FBI CDE state extracts (`NIBRS_ARRESTEE_GROUPB.csv`, 2022–2025) omit `agency_id` and `incident_id` and therefore cannot be attributed to specific agencies; `arrest_group = 'B'` rows here represent Group B arrests linked to NIBRS incidents in `NIBRS_ARRESTEE.csv`.
- Arrest records reflect law enforcement arrests reported via NIBRS, not convictions or total criminal activity, and agencies joined NIBRS on staggered start dates (SAPD and BCSO in Nov 2020; Schertz in Jan 2021).
- Contains no street-level coordinates or personal identifying information (names, DOBs, booking numbers are never present in FBI NIBRS public extracts).

## Known Biases, Caveats & Data Preparation

- Harmonized across 2018–2025 Texas NIBRS extracts (`OFFENSE_TYPE_ID` pre-2021 vs. `offense_code` 2021–2025; `DD-MON-YY` vs. ISO `YYYY-MM-DD`).
- 37 of the 42 verified Bexar ORIs recorded incident-linked arrests during 2018–2025. A small number of late arrests for December 2025 incidents carry January–February 2026 `arrest_date` values.
- Non-spatial tabular Parquet sorted by `(ori, arrest_date, arrestee_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Official References & Provenance

- **Authoritative source portal:** [FBI Crime Data Explorer Downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **License / Terms:** `CC0-1.0` — U.S. Federal Government Public Domain ([17 U.S.C. § 105](https://www.usa.gov/government-copyright))
- **Hosting:** [Source Cooperative](https://source.coop/isaaccorley/210maps)
