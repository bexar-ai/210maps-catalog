# COVID-19 Weekly Surveillance Data

**[Open in data browser](https://210maps.com/#/public-health/covid-19-weekly-surveillance/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

**TO DOWNLOAD THE DATASET, CLICK ON THE "Download" BUTTON** This is the weekly information that is used in the public CoVID-19 Surveillance and Progress and Warnings Dashboards. Each field is updated weekly since the first date the data was tracked. The Surveillance Dashboard is live and available here . This data reflects information provided by the City of San Antonio Metro Health Department, and is released weekly on Tuesday evenings; on the City of San Antonio CoVID-19 website.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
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
| `reporting_date` | `integer` | Reporting Date (ArcGIS field `reporting_date`). |
| `report_week` | `string` | Report Week (ArcGIS field `report_week`). |
| `case_count_weekly_change` | `double` | Case Count Weekly Change (ArcGIS field `case_count_weekly_change`). |
| `cumulative_case_count` | `double` | Cumulative Case Count (ArcGIS field `cumulative_case_count`). |
| `death_count_weekly_change` | `double` | Death Count Weekly Change (ArcGIS field `death_count_weekly_change`). |
| `cumulative_death_count` | `double` | Cumulative Death Count (ArcGIS field `cumulative_death_count`). |
| `average_strac_covid_pos_hosp` | `double` | Average of STRAC COVID Positive in Hospital (ArcGIS field `average_strac_covid_pos_hosp`). |
| `average_strac_covid_pos_icu` | `double` | Average of STRAC COVID Positive in ICU (ArcGIS field `average_strac_covid_pos_icu`). |
| `average_strac_covid_pos_vent` | `double` | Average of STRAC COVID Positive on Ventilator (ArcGIS field `average_strac_covid_pos_vent`). |
| `average_of_strac_total_vent` | `double` | Average of STRAC Total Ventilators (ArcGIS field `average_of_strac_total_vent`). |
| `average_of_strac_avail_vent` | `double` | Average of STRAC Available Ventilators (ArcGIS field `average_of_strac_avail_vent`). |
| `average_of_strac_total_staffbds` | `double` | Average of STRAC Total Staffed Beds (ArcGIS field `average_of_strac_total_staffbds`). |
| `average_of_strac_avail_staffbds` | `double` | Average of STRAC Available Staffed Beds (ArcGIS field `average_of_strac_avail_staffbds`). |
| `note_1` | `integer` | Note 1 (ArcGIS field `note_1`). |
| `note_2` | `integer` | Note 2 (ArcGIS field `note_2`). |
| `cases_per_100k_pop` | `double` | Cases per 100k Population (ArcGIS field `cases_per_100k_pop`). |
| `cases_per_100k_pop_change` | `double` | Change in Cases per 100k Population (ArcGIS field `cases_per_100k_pop_change`). |
| `new_covid19_adm_per100k` | `double` | New CoVID-19 Admissions per 100k Population (ArcGIS field `new_covid19_adm_per100k`). |
| `new_covid19_adm_per100k_chng` | `double` | Change in New CoVID-19 Admissions per 100k Population (ArcGIS field `new_covid19_adm_per100k_chng`). |
| `perc_of_staffed_covid` | `double` | Percent of Staffed Inpatient Beds in Use by Patients with Confirmed COVID-19 (ArcGIS field `perc_of_staffed_covid`). |
| `perc_of_staffed_covid_change` | `double` | Change in Percent of Staffed Inpatient Beds in Use by Patients with Confirmed COVID-19 (ArcGIS field `perc_of_staffed_covid_change`). |
| `_7_day_case_average` | `double` | 7-Day Case Average (ArcGIS field `_7_day_case_average`). |
| `change_in_7_day_case_average` | `double` | Change in 7-Day Case Average (ArcGIS field `change_in_7_day_case_average`). |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream ArcGIS layer mixes raw `EPSG:3857` Web Mercator meters into `EPSG:4326` coordinates on some rows; ingestion detects and normalizes out-of-range coordinates or drops placeholder `(0, 0)` geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/datasets/d4ae05fe721c420789604e54abfed6af_0](https://cosacovid-cosagis.hub.arcgis.com/datasets/d4ae05fe721c420789604e54abfed6af_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
