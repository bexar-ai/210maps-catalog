# COVID-19 Weekly Summary Data

**[Open in data browser](https://210maps.com/#/public-health/covid-19-weekly-data/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

**TO DOWNLOAD THE DATASET, CLICK ON THE "Download" BUTTON** This is the weekly information that is used in the public CoVID-19 Surveillance, Trends, and Progress and Warnings Dashboards. Each field is updated weekly since the first date the data was tracked. The Surveillance Dashboard is live and available here .

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-data/covid-19-weekly-data.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-data/covid-19-weekly-data.parquet');
```

### Category Breakdown by `current_testing_capacity`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by current_testing_capacity
SELECT "current_testing_capacity", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-data/covid-19-weekly-data.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `objectid` | `integer` | Publisher field `objectid` (`INTEGER`); no separate upstream field definition published. |
| `globalid` | `string` | Publisher field `globalid` (`VARCHAR`); no separate upstream field definition published. |
| `reporting_date` | `double` | Reporting Date (ArcGIS field `reporting_date`). |
| `doubling_rate` | `double` | Doubling Rate (ArcGIS field `doubling_rate`). |
| `current_testing_capacity` | `double` | Current Testing Capacity (ArcGIS field `current_testing_capacity`). |
| `available_contact_tracing_perso` | `double` | Available Contact Tracing Personnel (ArcGIS field `available_contact_tracing_perso`). |
| `daily_contact_tracing_need` | `double` | Daily Contact Tracing Need (ArcGIS field `daily_contact_tracing_need`). |
| `trained_case_and_contact_tracin` | `double` | Trained Case and Contact Tracing Personnel (ArcGIS field `trained_case_and_contact_tracin`). |
| `estimated_active_cases` | `double` | Estimated Active Cases (ArcGIS field `estimated_active_cases`). |
| `estimated_recovered` | `double` | Estimated Recovered (ArcGIS field `estimated_recovered`). |
| `average_daily_cases` | `double` | Average Daily Cases (ArcGIS field `average_daily_cases`). |
| `casecontact_tracing_capacity` | `double` | Case/Contact Tracing Capacity (ArcGIS field `casecontact_tracing_capacity`). |
| `testing_capacity_multiplier` | `double` | Testing Capacity Multiplier (ArcGIS field `testing_capacity_multiplier`). |
| `cases_per_100000_using_moving_a` | `double` | Cases per 100,000 (using moving average) (ArcGIS field `cases_per_100000_using_moving_a`). |
| `previous_week_cases_per_100000` | `double` | Weekly Change in Cases per 100,000 (ArcGIS field `previous_week_cases_per_100000`). |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; stored as tabular Parquet with Bexar County area-of-interest bbox.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/datasets/7bd2ab5a2bca47a192d0145fd623b039_0](https://cosacovid-cosagis.hub.arcgis.com/datasets/7bd2ab5a2bca47a192d0145fd623b039_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
