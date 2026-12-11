# COVID-19 Cases and Deaths by Age Group

**[Open in data browser](https://210maps.com/#/public-health/covid-19-age-groups-tracker/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

**TO DOWNLOAD THE DATASET, CLICK ON THE "Download" BUTTON** CoVID-19 Cases and Deaths reported weekly grouped by Age. This data is contains the data reported on Monday going back to March 23rd, the first date available for the data. The Attribute fields are in groups of 10 years with the exception of the first grouping; 0-19. The counts in each record are cumulative up to the date of the record.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet');
```

### Category Breakdown by `Date`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Date
SELECT "Date", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-age-groups-tracker/covid-19-age-groups-tracker.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Date` | `double` | The date that the data was reported. |
| `Cases_0_19` | `double` | Cases where the positive person was between the age of 0 and 19 at the time of the event. |
| `Cases_20_29` | `double` | Cases where the positive person was between the age of 20 and 29 at the time of the event. |
| `Cases_30_39` | `double` | Cases where the positive person was between the age of 30 and 39 at the time of the event. |
| `Cases_40_49` | `double` | Cases where the positive person was between the age of 40 and 49 at the time of the event. |
| `Cases_50_59` | `double` | Cases where the positive person was between the age of 50 and 59 at the time of the event. |
| `Cases_60_69` | `double` | Cases where the positive person was between the age of 60 and 69 at the time of the event. |
| `Cases_70_79` | `double` | Cases where the positive person was between the age of 70 and 79 at the time of the event. |
| `Cases_80_89` | `double` | Cases where the positive person was between the age of 80 and 89 at the time of the event. |
| `Cases_90_99` | `double` | Cases where the positive person was between the age of 90 and 99 at the time of the event. |
| `Cases_100_109` | `double` | Cases where the positive person was between the age of 100 and 109 at the time of the event. |
| `Deaths_0_19` | `double` | Deaths where the positive person was between the age of 0 and 19. |
| `Deaths_20_29` | `double` | Deaths where the positive person was between the age of 20 and 29. |
| `Deaths_30_39` | `double` | Deaths where the positive person was between the age of 30 and 39. |
| `Deaths_40_49` | `double` | Deaths where the positive person was between the age of 40 and 49. |
| `Deaths_50_59` | `double` | Deaths where the positive person was between the age of 50 and 59. |
| `Deaths_60_69` | `double` | Deaths where the positive person was between the age of 60 and 69. |
| `Deaths_70_79` | `double` | Deaths where the positive person was between the age of 70 and 79. |
| `Deaths_80_89` | `double` | Deaths where the positive person was between the age of 80 and 89. |
| `Deaths_Cases_90_99` | `double` | Deaths where the positive person was between the age of 90 and 99. |
| `Deaths_Cases_100_109` | `double` | Deaths where the positive person was between the age of 100 and 109. |
| `ObjectId` | `integer` | ArcGIS internal sequential object identifier. |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/maps/931bd887988641a7b467bb338adac895_0](https://cosacovid-cosagis.hub.arcgis.com/maps/931bd887988641a7b467bb338adac895_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
