# TCOLE Annual Traffic Stops & Racial Profiling Reports (Bexar County, 2011–2025)

**[Open in data browser](https://210maps.com/#/public-safety/tcole-bexar-traffic-stops/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Fifteen-year longitudinal panel (2011–2025) of Texas Commission on Law Enforcement (TCOLE) Annual Racial Profiling & Motor Vehicle Stop Reports covering all Bexar County and Bexar-straddling law enforcement agencies (63 agencies in 2025, including all 27 suburban municipalities such as Grey Forest PD and Saint Hedwig Marshal's Office, all 4 Bexar County Constables, BCSO, SAPD, Airport/Park/Municipal Marshals, VIA Metro Transit PD, ISD PDs, and university PDs). Harmonizes four TCOLE schema vintages (2011–2015, 2016–2017, 2018, 2019–2025) into a clean agency-year table covering total stops, driver sex and race/ethnicity, race known prior to stop, stop reasons, roadway locations, searches, search reasons, contraband discoveries, warnings/citations/arrests, and physical force.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/tcole-bexar-traffic-stops.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, total_stops, search_conducted_yes, search_rate_pct, contraband_hit_rate_pct, result_citation, result_arrest
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tcole-bexar-traffic-stops/tcole-bexar-traffic-stops.parquet')
WHERE year = 2025 AND total_stops > 0
ORDER BY total_stops DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `year` | `integer` | Reporting calendar year (2011–2025). |
| `department_number` | `string` | 6-digit TCOLE agency department identifier (zero-padded; `029xxx` denotes Bexar County agencies). |
| `agency_name` | `string` | Canonical TCOLE law enforcement agency name (latest reported name per department number, primary Parquet sort key). |
| `agency_name_raw` | `string` | Agency name as filed in that calendar year's TCOLE racial profiling workbook. |
| `county` | `string` | Primary county of the agency (`Bexar`, plus Bexar-straddling `Guadalupe` [Schertz/Cibolo] and `Atascosa` [Lytle]). |
| `zip_code` | `string` | 5-digit agency ZIP code. |
| `filing_status` | `string` | TCOLE statutory filing status (`Full`, `Exempt`, `Partial`, or legacy pre-2019 tier). |
| `total_stops` | `integer` | Total motor vehicle stops reported for the year (derived from race sum in 2011–2015 where TCOLE did not publish a total column). |
| `sex_female` | `integer` | Stops involving female drivers. |
| `sex_male` | `integer` | Stops involving male drivers. |
| `race_alaska_native_american_indian` | `integer` | Stops involving Alaska Native / American Indian drivers. |
| `race_asian_pacific_islander` | `integer` | Stops involving Asian / Pacific Islander drivers. |
| `race_black` | `integer` | Stops involving Black / African American drivers. |
| `race_white` | `integer` | Stops involving White / Caucasian drivers. |
| `race_hispanic_latino` | `integer` | Stops involving Hispanic / Latino drivers. |
| `race_middle_eastern` | `integer` | Stops involving Middle Eastern drivers (separate TCOLE category in 2011–2018; merged by TCOLE into other categories starting 2019). |
| `race_known_yes` | `integer` | Stops where driver race/ethnicity was known to the officer prior to the stop. |
| `race_known_no` | `integer` | Stops where driver race/ethnicity was not known prior to the stop. |
| `reason_violation_of_law` | `integer` | Stops initiated for a non-traffic violation of law. |
| `reason_preexisting_knowledge` | `integer` | Stops initiated based on preexisting knowledge (e.g., warrant or BOLO). |
| `reason_moving_traffic` | `integer` | Stops initiated for a moving traffic violation. |
| `reason_vehicle_traffic` | `integer` | Stops initiated for a vehicle equipment or registration traffic violation. |
| `location_city_street` | `integer` | Stops occurring on a city street. |
| `location_us_highway` | `integer` | Stops occurring on a U.S. highway. |
| `location_county_road` | `integer` | Stops occurring on a county road. |
| `location_state_highway` | `integer` | Stops occurring on a state highway (reported separately starting 2019). |
| `location_private_other` | `integer` | Stops occurring on private property or other roadway locations. |
| `search_conducted_yes` | `integer` | Motor vehicle stops in which a search was conducted. |
| `search_conducted_no` | `integer` | Motor vehicle stops in which no search was conducted. |
| `search_reason_consent` | `integer` | Searches conducted based on driver consent. |
| `search_reason_contraband_plain_view` | `integer` | Searches conducted due to contraband or evidence in plain view. |
| `search_reason_probable_cause` | `integer` | Searches conducted based on probable cause. |
| `search_reason_inventory` | `integer` | Inventory searches of impounded vehicles. |
| `search_reason_incident_to_arrest` | `integer` | Searches conducted incident to arrest. |
| `contraband_discovered_yes` | `integer` | Searches in which contraband was discovered. |
| `contraband_discovered_no` | `integer` | Searches in which no contraband was discovered. |
| `contraband_drugs` | `integer` | Searches discovering illegal drugs or paraphernalia. |
| `contraband_currency` | `integer` | Searches discovering illicit currency. |
| `contraband_weapons` | `integer` | Searches discovering weapons. |
| `contraband_alcohol` | `integer` | Searches discovering contraband alcohol. |
| `contraband_stolen_property` | `integer` | Searches discovering stolen property. |
| `contraband_other` | `integer` | Searches discovering other contraband. |
| `result_verbal_warning` | `integer` | Stops resulting in a verbal warning (reported separately starting 2019). |
| `result_written_warning` | `integer` | Stops resulting in a written warning (reported separately starting 2019). |
| `result_citation` | `integer` | Stops resulting in a traffic citation. |
| `result_written_warning_and_arrest` | `integer` | Stops resulting in both a written warning and an arrest (starting 2019). |
| `result_citation_and_arrest` | `integer` | Stops resulting in both a citation and an arrest. |
| `result_arrest` | `integer` | Stops resulting in an arrest. |
| `arrest_penal_code` | `integer` | Arrests based on a Texas Penal Code violation. |
| `arrest_traffic` | `integer` | Arrests based on a Texas Traffic Law violation. |
| `arrest_city_ordinance` | `integer` | Arrests based on a municipal ordinance violation. |
| `arrest_warrant` | `integer` | Arrests based on an outstanding warrant. |
| `physical_force_yes` | `integer` | Stops in which physical force resulting in bodily injury was used (reported starting 2019). |
| `physical_force_no` | `integer` | Stops in which no physical force resulting in bodily injury was used (reported starting 2019). |
| `physical_force_injury_suspect` | `integer` | Physical-force stops resulting in bodily injury to the suspect (reported starting 2022). |
| `physical_force_injury_officer` | `integer` | Physical-force stops resulting in bodily injury to the officer (reported starting 2022). |
| `physical_force_injury_both` | `integer` | Physical-force stops resulting in bodily injury to both suspect and officer (reported starting 2022). |
| `search_rate_pct` | `double` | Derived percentage of total stops resulting in a search (`100 * search_conducted_yes / total_stops`). |
| `contraband_hit_rate_pct` | `double` | Derived percentage of searches discovering contraband (`100 * contraband_discovered_yes / search_conducted_yes`). |

## Suggested Uses

- Analyzing 15-year traffic stop volumes, search rates (`search_rate_pct`), and contraband hit rates (`contraband_hit_rate_pct`) across every Bexar County municipality, constable precinct, and sheriff's office.
- Providing complete policing visibility for small Bexar municipalities (`Grey Forest`, `Saint Hedwig`) that do not appear in annual DPS UCR tables.

## Application Limitations & Inappropriate Uses

- TCOLE statutory reporting forms expanded in 2019 (adding verbal/written warning splits, state highways, and physical force, and retiring the separate Middle Eastern race category) and again in 2022 (adding suspect/officer/both bodily injury fields); unavailable historical columns are null.
- Exempt agencies (agencies that do not routinely perform motor vehicle stops) report null or zero `total_stops` under `filing_status = 'Exempt'`.

## Known Biases, Caveats & Data Preparation

- All personal contact fields (`chief_admin`, `report_officer`, `email`, `phone`, `signature`, `mailing_address`) were stripped prior to publication for strict zero-PII hygiene.
- HTML entities in 2018 department names were decoded, cross-year rows embedded in the 2024 TCOLE workbook were filtered out, and agencies were deduplicated on `(year, department_number)`.

## Official References & Provenance

- **Authoritative source page:** [https://www.tcole.texas.gov/content/racial-profiling-reports](https://www.tcole.texas.gov/content/racial-profiling-reports)
- **Producer:** [Texas Commission on Law Enforcement (TCOLE)](https://www.tcole.texas.gov/)
- **License / Terms:** `other` ([Texas Public Government Statistical Data (Tex. Code Crim. Proc. Art. 2B.0054)](https://www.tcole.texas.gov/content/racial-profiling-reports))
