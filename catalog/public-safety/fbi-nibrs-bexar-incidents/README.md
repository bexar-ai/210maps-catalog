# FBI NIBRS Reported Crime Incidents & Offenses — All 42 Bexar County Agencies (2018–2025)

**[Open in data browser](https://210maps.com/#/public-safety/fbi-nibrs-bexar-incidents/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for sort keys, spatial join conventions, upstream quirks, and runnable DuckDB recipes.

## Overview

Incident- and offense-level FBI National Incident-Based Reporting System (NIBRS) records from annual Texas statewide extracts (2018–2025), filtered to all 42 verified Bexar County and Bexar-straddling law enforcement agencies (ORIs) — covering San Antonio PD, Bexar County Sheriff's Office, 25 suburban municipal police departments (Alamo Heights, Helotes, Live Oak, Schertz, Universal City, Converse, Leon Valley, Selma, Fair Oaks Ranch, Castle Hills, Windcrest, Kirby, Balcones Heights, Hollywood Park, Hill Country Village, Olmos Park, Shavano Park, Terrell Hills, Elmendorf, Somerset, China Grove, Von Ormy, Sandy Oaks, Lytle, Saint Hedwig), 6 ISD police departments, 6 university/college police departments, VIA Metro Transit PD, Bexar County Constable Precinct 3, and Universal City Fire Marshal.

Published by the Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer) as a U.S. Federal Government work in the public domain (`17 U.S.C. § 105`). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count, count(DISTINCT ori) AS agencies
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet');
```

### Compare Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (2021–2025)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT municipality,
       agency_name,
       count(DISTINCT incident_id) AS incidents,
       count(*) AS offense_rows,
       sum(CASE WHEN crime_against = 'Person' THEN 1 ELSE 0 END) AS person_offenses,
       sum(CASE WHEN crime_against = 'Property' THEN 1 ELSE 0 END) AS property_offenses
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-nibrs-bexar-incidents/fbi-nibrs-bexar-incidents.parquet')
WHERE year BETWEEN 2021 AND 2025
  AND agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY incidents DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ori` | `string` | 9-character FBI Originating Agency Identifier (ORI) for the reporting Bexar County or straddling-county law enforcement agency (primary Parquet sort key). |
| `agency_name` | `string` | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `string` | FBI agency classification (`City`, `County`, `University or College`, or `Other` for ISD, transit, constable, and fire marshal agencies). |
| `municipality` | `string` | Normalized Bexar-area municipality, unincorporated county (`Unincorporated Bexar County`), or school district label for cross-jurisdiction comparisons. |
| `counties` | `string` | Comma-separated Texas county name(s) served by the agency (`BEXAR` or multi-county straddling list such as `BEXAR, COMAL, GUADALUPE`). |
| `straddles_county_line` | `boolean` | Boolean flag indicating whether the agency jurisdiction straddles Bexar County and an adjacent county (Lytle, Elmendorf, Selma, Fair Oaks Ranch, Schertz, San Antonio). |
| `incident_id` | `integer` | Unique FBI NIBRS incident identifier (multiple offenses within one incident share the same `incident_id`). |
| `offense_id` | `integer` | Unique FBI NIBRS offense record identifier (primary key per row when combined with `incident_id`). |
| `incident_date` | `datetime` | Calendar date the incident occurred or was reported (`YYYY-MM-DD`, secondary Parquet sort key). |
| `year` | `integer` | Calendar year extracted from `incident_date` (2018–2025). |
| `month` | `integer` | Calendar month (1–12) extracted from `incident_date`. |
| `incident_hour` | `integer` | Hour of day (0–23) the incident occurred, or null when unknown/unreported. |
| `offense_code` | `string` | Standard 3-character FBI NIBRS Group A offense code (e.g., `13A` Aggravated Assault, `23F` Theft From Motor Vehicle, `240` Motor Vehicle Theft). |
| `offense_name` | `string` | Decoded FBI NIBRS offense description corresponding to `offense_code`. |
| `offense_category` | `string` | Decoded FBI NIBRS high-level offense category (e.g., `Assault Offenses`, `Larceny/Theft Offenses`, `Burglary/Breaking & Entering`, `Fraud Offenses`). |
| `crime_against` | `string` | NIBRS target classification (`Person`, `Property`, `Society`, or `Not a Crime`). |
| `attempted_completed` | `string` | Whether the offense was `Completed` or `Attempted`. |
| `location_name` | `string` | Decoded NIBRS location type where the offense occurred (e.g., `Residence/Home`, `Highway/Road/Alley/Street/Sidewalk`, `Parking/Drop Lot/Garage`). |
| `weapon_types` | `string` | Semicolon-delimited list of decoded weapon/force types recorded for this offense (e.g., `Handgun`, `Personal Weapons`), or null when no weapon applies or was reported. |
| `bias_desc` | `string` | Semicolon-delimited list of decoded NIBRS bias motivation descriptions (`None (No Bias)` for non-bias incidents; specific bias category when hate-motivated). |
| `cleared_exceptionally` | `string` | Decoded NIBRS exceptional clearance status for the incident (`Not Applicable` for normal or uncleared incidents, or specific exceptional clearance reason such as `Prosecution Declined`). |
| `num_offenses` | `integer` | Total count of Group A offense records attached to this `incident_id`. |
| `num_victims` | `integer` | Total count of victim records attached to this `incident_id`. |
| `num_arrestees` | `integer` | Total count of incident-linked arrestee records attached to this `incident_id`. |

## Suggested Uses

- Comparing multi-year violent, property, and society crime trends across San Antonio PD, Bexar County Sheriff's Office, and all 25 suburban Bexar County municipal police departments (including Alamo Heights, Helotes, Live Oak, Schertz, Universal City, Converse, Leon Valley, and Selma).
- Analyzing weapon involvement, location types, time-of-day distributions, and exceptional clearances across suburban vs. urban jurisdictions.
- Joining `municipality` to `boundaries/other-cities-towns`, `boundaries/cosa-boundary`, and `boundaries/bexar-county-boundary` for countywide choropleth mapping.

## Application Limitations & Inappropriate Uses

- FBI NIBRS extracts do not contain street addresses or incident coordinates; spatial granularity is agency jurisdiction (`ori` / `municipality`). Do not infer street-level hotspots from agency-level counts.
- Agencies transitioned into NIBRS at different dates (e.g., SAPD and BCSO began NIBRS reporting in November 2020; Schertz PD and Terrell Hills PD in January 2021; Von Ormy PD and Sandy Oaks PD in 2025; Saint Hedwig PD in January 2026). Multi-year county totals prior to 2021 reflect partial agency participation.
- Each row represents one offense within an incident; use `count(DISTINCT incident_id)` when counting unique incidents rather than offense rows.
- Straddling-county agencies (`straddles_county_line = true`: Schertz, Selma, Fair Oaks Ranch, Elmendorf, Lytle, San Antonio) report all incidents within their entire municipal jurisdiction, including portions outside Bexar County.

## Known Biases, Caveats & Data Preparation

- Constructed from all 8 annual FBI CDE Texas NIBRS bulk ZIP archives (`nibrs/incident/{2018..2025}/TX-{YEAR}.zip`), harmonizing pre-2021 (`OFFENSE_TYPE_ID`, `DD-MON-YY` dates) and 2021–2025 (`offense_code`, ISO `YYYY-MM-DD` dates) schemas.
- Filtered strictly to the 42 verified Bexar County and Bexar-straddling ORIs; 39 agencies reported incidents during 2018–2025 (Saint Hedwig PD joined NIBRS in January 2026, while Southwest ISD PD and Universal City Fire Marshal recorded zero published incidents through 2025).
- Non-spatial tabular Parquet sorted by `(ori, incident_date, incident_id, offense_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression; `extent.spatial.bbox` reflects the Bexar County area of interest.

## Official References & Provenance

- **Authoritative source portal:** [FBI Crime Data Explorer Downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **License / Terms:** `CC0-1.0` — U.S. Federal Government Public Domain ([17 U.S.C. § 105](https://www.usa.gov/government-copyright))
- **Hosting:** [Source Cooperative](https://source.coop/isaaccorley/210maps)
