# FBI Reported Hate Crime Incidents — Bexar County Agencies (1991–2025)

**[Open in data browser](https://210maps.com/#/public-safety/fbi-bexar-hate-crimes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for sort keys, spatial join conventions, upstream quirks, and runnable DuckDB recipes.

## Overview

Incident-level bias-motivated crime records from the FBI Crime Data Explorer Hate Crime Statistics bulk release (`hate_crime.zip`, 1991–2025), filtered to all 42 verified Bexar County and Bexar-straddling ORIs. Includes incident date, agency, offense type, location type, bias motivation, victim counts/types, and offender counts/demographics across 27 reporting Bexar-area agencies.

Published by the Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer) as a U.S. Federal Government work in the public domain (`17 U.S.C. § 105`). Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count, count(DISTINCT ori) AS agencies
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet');
```

### Compare Reported Hate Crimes Across Alamo Heights, Helotes, Live Oak, Schertz, Universal City, BCSO & SAPD (1992–2025)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT municipality,
       agency_name,
       count(*) AS hate_crime_incidents,
       sum(victim_count) AS total_victims,
       min(data_year) AS first_year,
       max(data_year) AS last_year
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/fbi-bexar-hate-crimes/fbi-bexar-hate-crimes.parquet')
WHERE agency_type IN ('City', 'County')
  AND municipality IN (
      'Alamo Heights', 'Helotes', 'Live Oak', 'Schertz',
      'Universal City', 'Unincorporated Bexar County', 'San Antonio'
  )
GROUP BY municipality, agency_name
ORDER BY hate_crime_incidents DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ori` | `string` | 9-character FBI Originating Agency Identifier (ORI) for the reporting Bexar County or straddling-county agency (primary Parquet sort key). |
| `agency_name` | `string` | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `string` | FBI agency classification (`City`, `County`, `University or College`, or `Other`). |
| `municipality` | `string` | Normalized Bexar-area municipality, unincorporated county (`Unincorporated Bexar County`), or school district label. |
| `counties` | `string` | Comma-separated Texas county name(s) served by the agency. |
| `straddles_county_line` | `boolean` | Boolean flag indicating whether the agency jurisdiction straddles Bexar County and an adjacent county. |
| `incident_id` | `integer` | Unique FBI Hate Crime incident identifier. |
| `incident_date` | `datetime` | Calendar date of the reported hate crime incident (`YYYY-MM-DD`, secondary Parquet sort key). |
| `data_year` | `integer` | FBI reporting year of the incident. |
| `population_group_description` | `string` | FBI population-size stratum description for the reporting agency. |
| `offense_name` | `string` | Decoded offense(s) committed in the hate crime incident (semicolon-delimited when multiple offenses occurred). |
| `location_name` | `string` | Decoded location type(s) where the incident occurred. |
| `bias_desc` | `string` | Decoded FBI bias motivation category (e.g., `Anti-Black or African American`, `Anti-Hispanic or Latino`, `Anti-Jewish`, `Anti-Gay (Male)`). |
| `victim_types` | `string` | Decoded victim type(s) targeted (`Individual`, `Business`, `Religious Organization`, `Government`, `Society/Public`, etc.). |
| `victim_count` | `integer` | Total count of victims in the incident. |
| `adult_victim_count` | `integer` | Count of adult individual victims (populated in recent NIBRS reporting years; null in legacy SRS years). |
| `juvenile_victim_count` | `integer` | Count of juvenile individual victims (populated in recent NIBRS reporting years; null in legacy SRS years). |
| `total_individual_victims` | `integer` | Total count of individual (person) victims. |
| `total_offender_count` | `integer` | Total count of suspected offenders (0 indicates unknown number of offenders in FBI coding). |
| `adult_offender_count` | `integer` | Count of adult suspected offenders (populated in recent years; null in legacy years). |
| `juvenile_offender_count` | `integer` | Count of juvenile suspected offenders (populated in recent years; null in legacy years). |
| `offender_race` | `string` | Reported race of suspected offender(s), or `Unknown`. |
| `offender_ethnicity` | `string` | Reported ethnicity of suspected offender(s), or `Unknown` / `Not Specified`. |
| `multiple_offense` | `string` | Single (`S`) vs. multiple (`M`) offense indicator. |
| `multiple_bias` | `string` | Single (`S`) vs. multiple (`M`) bias motivation indicator. |

## Suggested Uses

- Analyzing multi-decade (1992–2025) trends in bias-motivated offenses, target groups, and location types across San Antonio, unincorporated Bexar County, and suburban municipalities.
- Comparing bias-motivated incident reporting across municipal, county, campus, and school district police departments.

## Application Limitations & Inappropriate Uses

- Reported hate crime counts strongly reflect victim reporting rates, agency investigation protocols, and voluntary/statutory agency participation; zero rows for a municipality or year do not prove zero bias-motivated incidents occurred.
- Contains no street addresses or coordinates; spatial granularity is agency jurisdiction (`ori` / `municipality`).
- Several demographic breakdown columns (`adult_victim_count`, `juvenile_victim_count`, `adult_offender_count`, `juvenile_offender_count`) were introduced in later reporting years and are null in historical 1990s–2010s records.

## Known Biases, Caveats & Data Preparation

- Filtered from FBI CDE `additional-datasets/hate-crime/hate_crime.zip` (`hate_crime.csv`) to the 42 verified Bexar ORIs; 27 agencies reported at least one incident between 1992-02-27 and 2025-12-13.
- Upstream column typo `pug_agency_name` was replaced with canonical `agency_name` and normalized `municipality` from the verified Bexar ORI directory.
- Non-spatial tabular Parquet sorted by `(ori, incident_date, incident_id)` with `ROW_GROUP_SIZE=16384` and `ZSTD` compression.

## Official References & Provenance

- **Authoritative source portal:** [FBI Crime Data Explorer Downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **License / Terms:** `CC0-1.0` — U.S. Federal Government Public Domain ([17 U.S.C. § 105](https://www.usa.gov/government-copyright))
- **Hosting:** [Source Cooperative](https://source.coop/isaaccorley/210maps)
