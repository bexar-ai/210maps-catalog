# FBI LEOKA Law Enforcement Officers Assaulted — Bexar County Agencies (1995–2025)

**[Open in data browser](https://210maps.com/#/public-safety/fbi-bexar-leoka/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for sort keys, spatial join conventions, upstream quirks, and runnable DuckDB recipes.

## Overview

Annual agency-by-activity counts of law enforcement officers assaulted in the line of duty from the FBI Crime Data Explorer Law Enforcement Officers Killed and Assaulted (LEOKA, `LEOKA_1995_2025.zip`, 1995–2025), filtered to all 42 verified Bexar County and Bexar-straddling ORIs. Breaks down assaults by officer activity (disturbance calls, traffic stops, arrest attempts, ambushes, prisoner transport), patrol assignment type, weapon used, and clearance count across 33 reporting Bexar-area agencies.

Published by the Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer) as a U.S. Federal Government work in the public domain (`17 U.S.C. § 105`). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count, count(DISTINCT ori) AS agencies
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet');
```

### Compare Officer Assaults by Weapon & Activity Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (1995–2025)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT municipality,
       agency_name,
       sum(total_assaults_by_assignment) AS total_assaults,
       sum(weapon_firearm) AS firearm_assaults,
       sum(weapon_knife) AS knife_assaults,
       sum(weapon_hands_fists_feet) AS hands_fists_feet,
       sum(cleared_count) AS cleared_assaults
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-leoka/fbi-bexar-leoka.parquet')
WHERE agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY total_assaults DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ori` | `string` | 9-character FBI Originating Agency Identifier (ORI) mapped deterministically to the verified Bexar County agency directory (primary Parquet sort key). |
| `agency_name` | `string` | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `string` | FBI agency classification (`City`, `County`, `University or College`, or `Other`). |
| `municipality` | `string` | Normalized Bexar-area municipality, unincorporated county (`Unincorporated Bexar County`), or school district label. |
| `counties` | `string` | Comma-separated Texas county name(s) served by the agency. |
| `straddles_county_line` | `boolean` | Boolean flag indicating whether the agency jurisdiction straddles Bexar County and an adjacent county. |
| `data_year` | `integer` | Annual LEOKA reporting year (1995–2025, secondary Parquet sort key). |
| `population_group_desc` | `string` | FBI population-size stratum description for the agency. |
| `activity_code` | `string` | 2-digit FBI LEOKA officer activity code (`01` through `11`). |
| `activity_name` | `string` | Decoded FBI LEOKA officer activity description (e.g., `Responding to Disturbance Calls`, `Traffic Pursuits and Stops`, `Attempting Other Arrests`). |
| `two_officer_vehicle` | `integer` | Assaults on officers assigned to a two-officer patrol vehicle. |
| `one_officer_alone` | `integer` | Assaults on officers assigned to a one-officer vehicle operating alone. |
| `one_officer_assisted` | `integer` | Assaults on officers assigned to a one-officer vehicle operating with assistance. |
| `det_spe_alone` | `integer` | Assaults on detectives or special-assignment officers operating alone. |
| `det_spe_assisted` | `integer` | Assaults on detectives or special-assignment officers operating with assistance. |
| `other_alone` | `integer` | Assaults on officers in other assignments operating alone. |
| `other_assisted` | `integer` | Assaults on officers in other assignments operating with assistance. |
| `total_assaults_by_assignment` | `integer` | Sum of assaults across all 7 patrol/assignment columns for this agency, year, and activity. |
| `weapon_firearm` | `integer` | Assaults involving a firearm. |
| `weapon_knife` | `integer` | Assaults involving a knife or other cutting instrument. |
| `weapon_hands_fists_feet` | `integer` | Assaults involving personal weapons (hands, fists, feet). |
| `weapon_other` | `integer` | Assaults involving another dangerous weapon. |
| `total_assaults_by_weapon` | `integer` | Sum of assaults across all 4 weapon columns for this agency, year, and activity. |
| `cleared_count` | `integer` | Number of officer assaults cleared by arrest or exceptional means for this agency, year, and activity. |

## Suggested Uses

- Analyzing officer safety risk profiles by activity category (disturbance calls, arrest attempts, traffic stops, prisoner custody) and weapon type across SAPD, BCSO, and Bexar suburban police departments.
- Joining on `(ori, data_year)` with `fbi-bexar-police-staffing` to compute annual officer assault rates per 100 sworn officers.

## Application Limitations & Inappropriate Uses

- Upstream FBI LEOKA CSVs do not include an `ori` column; records were mapped to the 42 verified Bexar ORIs via exact `(state, pub_agency_name, pub_agency_unit, agency_type_name)` matching (explicitly excluding Live Oak County Sheriff in Live Oak County, TX).
- In upstream FBI LEOKA reporting, `total_assaults_by_assignment` and `total_assaults_by_weapon` can differ slightly on rare records when an agency submits partial weapon or assignment breakdowns.
- Reflects agency-year-activity aggregates only; contains no incident dates, coordinates, or individual officer details.

## Known Biases, Caveats & Data Preparation

- Upstream `LEOKA_1995_2025.zip` swaps the filenames of its two CSVs: `LEOKA_ASSAULT_TIME_WEAPON_INJURY_1995_2025.csv` actually holds the clean annual agency-by-activity assignment/weapon/clearance table used here, whereas `LEOKA_ASSIGNMENT_ACTIVITY_1995_2025.csv` exhibits a multi-month join fan-out bug in upstream FBI exports and contains no non-empty killed counts for Bexar County.
- 33 of the 42 verified Bexar ORIs reported at least one officer assault during 1995–2025.
- Non-spatial tabular Parquet sorted by `(ori, data_year, activity_code)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Official References & Provenance

- **Authoritative source portal:** [FBI Crime Data Explorer Downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **License / Terms:** `CC0-1.0` — U.S. Federal Government Public Domain ([17 U.S.C. § 105](https://www.usa.gov/government-copyright))
- **Hosting:** [Source Cooperative](https://source.coop/isaaccorley/210maps)
