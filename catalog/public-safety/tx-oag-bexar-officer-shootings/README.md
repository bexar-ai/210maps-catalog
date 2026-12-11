# Texas OAG Officer-Involved Shootings (Bexar County, 2015–2024)

**[Open in data browser](https://210maps.com/#/public-safety/tx-oag-bexar-officer-shootings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded Bexar County peace officer-involved shooting (OIS) incidents from September 2015 through July 2024 compiled from statutory Texas Office of the Attorney General reports (Tex. Code Crim. Proc. Art. 2A.206 & 2A.207) as cleaned and published by the Texas Justice Initiative (`shot_civilians.csv` [185 Bexar records] and `shot_officers.csv` [33 Bexar records], 218 total incidents). Covers SAPD, BCSO, Texas DPS, Balcones Heights PD, Universal City PD, VIA Metro Transit PD, OAG, Constable Pct 4, Alamo Colleges PD, Alamo Heights PD, and Leon Valley PD. All personal officer, civilian, and filer names, emails, and free-text narratives are stripped for strict zero-PII hygiene.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/tx-oag-bexar-officer-shootings.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, shoot_type, injured_or_deceased, count(*) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/tx-oag-bexar-officer-shootings.parquet')
GROUP BY 1, 2, 3
ORDER BY incidents DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ois_report_no` | `string` | Texas Office of the Attorney General Officer-Involved Shooting report number (synthetic row key where OAG report number was blank in legacy filings). |
| `shoot_type` | `string` | Incident direction (`Civilian Shot by Officer` or `Officer Shot by Civilian`). |
| `incident_date` | `string` | Date of the officer-involved shooting incident (`YYYY-MM-DD`). |
| `incident_year` | `integer` | Calendar year of the incident (2015–2024). |
| `agency_name` | `string` | Primary reporting law enforcement agency (standardized from OAG/TJI `agency_name_1`). |
| `agency_count` | `integer` | Number of law enforcement agencies listed on the shooting report. |
| `injured_or_deceased` | `string` | Harm outcome for the shot individual (`Deceased`, `Injured`, or `Unknown`). |
| `incident_city` | `string` | Municipality in which the shooting occurred. |
| `incident_zip` | `string` | 5-digit ZIP code of the incident location. |
| `incident_result_of` | `string` | Call or encounter type leading to the shooting (populated for civilian-shot reports). |
| `deadly_weapon` | `string` | Indicates whether the civilian was reported as carrying a deadly weapon (`TRUE`/`FALSE`). |
| `weapon_category` | `string` | Standardized weapon category reported in TJI media/OAG review. |
| `officer_on_duty` | `string` | Indicates whether the involved officer was on duty (`TRUE`/`FALSE`). |
| `multiple_officers_involved` | `string` | Indicates whether more than one officer discharged a firearm (`TRUE`/`FALSE`). |
| `num_officers_recorded` | `integer` | Number of involved officers recorded on the report. |
| `civilian_age` | `integer` | Age of the involved civilian in years (all personal names removed for privacy). |
| `civilian_race` | `string` | Reported race/ethnicity of the involved civilian. |
| `civilian_gender` | `string` | Reported gender of the involved civilian. |
| `officer_age` | `integer` | Age of the primary involved officer in years (all personal names removed for privacy). |
| `officer_race` | `string` | Reported race/ethnicity of the primary involved officer. |
| `officer_gender` | `string` | Reported gender of the primary involved officer. |
| `geocode_source` | `string` | Geocoding provenance (`US Census Geocoder`, `Bexar Address Points`, `ArcGIS Geocoder`, `OAG Embedded GPS Coordinates`, or `Bexar ZIP Centroid`). |
| `latitude` | `double` | Geocoded WGS84 latitude (decimal degrees). |
| `longitude` | `double` | Geocoded WGS84 longitude (decimal degrees). |
| `geometry` | `string` | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping spatial patterns of officer-involved shootings across San Antonio and Bexar County suburban jurisdictions by incident direction (`shoot_type`), fatality outcome (`injured_or_deceased`), and agency (`agency_name`).
- Analyzing multi-year trends in duty status, deadly weapon presence, and demographic distributions from statutory OAG filings.

## Application Limitations & Inappropriate Uses

- Texas statutory OIS reporting began in September 2015 and covers incidents where a peace officer shoots a civilian or a civilian shoots a peace officer resulting in injury or death; discharges causing no injury are excluded by statute.
- Geocoded coordinates are derived from reported OAG incident addresses (with exact provenance recorded in `geocode_source`; a small fraction of highway milepost or unnumbered locations fall back to ZIP/milepost centroids).

## Known Biases, Caveats & Data Preparation

- Combines Texas OAG statutory filings cleaned by Texas Justice Initiative (`tji-public-cleaned-datasets/shot_civilians.csv` and `shot_officers.csv`), attributing both Texas OAG and Texas Justice Initiative.
- Strictly scrubbed of all PII: removed civilian names, officer names, reporting-officer names/emails, raw street house numbers, and free-text narrative fields.

## Official References & Provenance

- **Authoritative source page:** [https://oag.my.site.com/oisreports/apex/OISReportsPage](https://oag.my.site.com/oisreports/apex/OISReportsPage)
- **Producer:** [Texas Office of the Attorney General / Texas Justice Initiative](https://texasjusticeinitiative.org/)
- **License / Terms:** `other` ([Texas Statutory Public Records (Texas OAG Art. 2A.206/2A.207, cleaned by Texas Justice Initiative)](https://www.texasattorneygeneral.gov/))
