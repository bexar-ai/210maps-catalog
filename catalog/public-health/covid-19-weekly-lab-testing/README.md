# COVID-19 Weekly Lab Testing Data

**[Open in data browser](https://210maps.com/#/public-health/covid-19-weekly-lab-testing/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

**TO DOWNLOAD THE DATASET, CLICK ON THE "Download" BUTTON** Weekly COVID-19 lab testing of San Antonio residents. Provided by San Antonio Metropolitan Health District. This data reflects information provided by the City of San Antonio Metro Health Department. Table is updated every Monday as of data closed out as of the previous Friday/Weekend. Tests are both molecular (PCR/NAAT) and antigen (FIA) tests, and represent tests on those in Bexar County only.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet');
```

### Category Breakdown by `Creator`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Creator
SELECT "Creator", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `objectid` | `integer` | Publisher field `objectid` (`INTEGER`); no separate upstream field definition published. |
| `globalid` | `string` | Publisher field `globalid` (`VARCHAR`); no separate upstream field definition published. |
| `CreationDate` | `integer` | ArcGIS Online feature creation timestamp (UTC milliseconds or ISO timestamp). |
| `Creator` | `string` | ArcGIS Online account identifier that created the feature. |
| `EditDate` | `integer` | ArcGIS Online last-edit timestamp (UTC milliseconds or ISO timestamp). |
| `Editor` | `string` | ArcGIS Online account identifier that last modified the feature. |
| `enter_web_posting_date` | `integer` | Enter Web Posting Date (ArcGIS field `enter_web_posting_date`). |
| `week_duration` | `string` | Week Duration (ArcGIS field `week_duration`). |
| `weekly_bexar_county_total_tests` | `integer` | Weekly Bexar County Total Tests (ArcGIS field `weekly_bexar_county_total_tests`). |
| `weekly_bexar_county_negative_an` | `integer` | Weekly Bexar County Negative and Inconclusive Tests (ArcGIS field `weekly_bexar_county_negative_an`). |
| `weekly_bexar_county_positive_te` | `integer` | Weekly Bexar County Positive Tests (ArcGIS field `weekly_bexar_county_positive_te`). |
| `percent_weekly_bexar_county_pos` | `double` | Percent Weekly Bexar County Positive Tests (ArcGIS field `percent_weekly_bexar_county_pos`). |
| `number_of_labs_included` | `integer` | Number of Labs Included (ArcGIS field `number_of_labs_included`). |
| `change_percent_weekly_bexar_cou` | `double` | Change - Percent Weekly Bexar County Positive Tests (ArcGIS field `change_percent_weekly_bexar_cou`). |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; stored as tabular Parquet with Bexar County area-of-interest bbox.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/datasets/6fd4d7a7d0db4318aa7a747081c6e29a_0](https://cosacovid-cosagis.hub.arcgis.com/datasets/6fd4d7a7d0db4318aa7a747081c6e29a_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
