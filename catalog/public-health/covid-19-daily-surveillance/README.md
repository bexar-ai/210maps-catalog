# COVID-19 Daily Surveillance Data

**[Open in data browser](https://210maps.com/#/public-health/covid-19-daily-surveillance/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is the daily information that are used in the public CoVID-19 Surveillance, Trends, and Progress and Warnings Dashboards. Each field is updated after 6pm CST Monday through Friday. Weekend data is added on Monday as individual records, along with Monday's reported data. The Surveillance Dashboard is live and available here . Backlog CoVID-19 cases are cases that are reported more than 14-days after the event date (date of Test or date of onset of symptoms).

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet');
```

### Category Breakdown by `deaths_daily_change`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by deaths_daily_change
SELECT "deaths_daily_change", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-daily-surveillance/covid-19-daily-surveillance.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `objectid` | `integer` | Publisher field `objectid` (`INTEGER`); no separate upstream field definition published. |
| `globalid` | `string` | Publisher field `globalid` (`VARCHAR`); no separate upstream field definition published. |
| `reporting_date` | `integer` | The date that the daily data is reported to the public. |
| `total_case_daily_change` | `double` | Total daily change refers to the difference in number of Bexar County Resident positive CoVID-19 cases from one day to the next. Data provided daily by the San Antonio Metropolitan Health District. |
| `total_case_cumulative` | `double` | Total Case Cumulative refers to the cumulative number of Bexar County Resident positive CoVID-19 cases by the reported date. Data provided daily by the San Antonio Metropolitan Health District. |
| `deaths_daily_change` | `double` | Deaths daily change refers to the difference in number of Bexar County Resident CoVID-19 deaths from one day to the next. Data provided daily by the San Antonio Metropolitan Health District. |
| `deaths_cumulative` | `double` | Deaths Cumulative refers to the cumulative number of Bexar County Resident CoVID-19 deaths by the reported date. Data provided daily by the San Antonio Metropolitan Health District. |
| `strac_covid_positive_in_hospita` | `double` | The total number of patients hospitalized in Bexar County Hospitals on the reported date who have tested positive for CoVID-19. Total number of ventilators at Bexar County Hospitals on the specified date. |
| `strac_covid_positive_in_icu` | `double` | The total number of patients in Intensive Care Units in Bexar County Hospitals on the reported date, who have tested positive for CoVID-19. Total number of ventilators at Bexar County Hospitals on the specified date. |
| `strac_covid_positive_on_ventila` | `double` | The total number of patients on ventilators in Bexar County Hospitals on the reported date, who have tested positive for CoVID-19. Total number of ventilators at Bexar County Hospitals on the specified date. |
| `strac_total_ventilators` | `double` | Total number of ventilators at Bexar County Hospitals on the specified date. Total number of ventilators at Bexar County Hospitals on the specified date. |
| `strac_available_ventilators` | `double` | Total number of available ventilators at Bexar County Hospitals on the specified date. Ventilators that are not currently being used. Total number of ventilators at Bexar County Hospitals on the specified date. |
| `strac_total_staffed_beds` | `double` | Total number of Staffed beds at Bexar County Hospitals on the specified date. Data reported daily by the Southwest Texas Regional Advisory Council (STRAC). |
| `strac_available_staffed_beds` | `double` | Total number of Available Staffed beds at Bexar County Hospitals on the specified date. Staffed beds that are currently not in use on the specified day. Data reported daily by the Southwest Texas Regional Advisory Council (STRAC). |
| `count_7_day_moving_avg` | `double` | 7-day Moving Average (Daily cases) (ArcGIS field `count_7_day_moving_avg`). |
| `change_in_7_day_moving_avg` | `double` | Change in 7-day Moving Average (Daily cases) (ArcGIS field `change_in_7_day_moving_avg`). |
| `deaths_under_investigation` | `double` | Deaths Under Investigation (ArcGIS field `deaths_under_investigation`). |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; non-spatial/dummy-geometry rows are stored cleanly as tabular Parquet with Bexar County area-of-interest bbox.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/datasets/169c6f6f455f48cea585f3624d11d393_0](https://cosacovid-cosagis.hub.arcgis.com/datasets/169c6f6f455f48cea585f3624d11d393_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
