# COVID-19 Cases and Deaths by Race and Ethnicity

**[Open in data browser](https://210maps.com/#/public-health/covid-19-race-ethnicity-tracker/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

**TO DOWNLOAD THE DATASET, CLICK ON THE "Download" BUTTON** CoVID-19 Cases and Deaths reported weekly grouped by Race/Ethnicity. This data is contains the data reported on Monday going back to March 23rd, the first date available for the data. The Attribute fields are either Race non-Hispanic/Latino or Hispanic/Latino. All people of a specific Race that identify as Hispanic/Latino fall into that category in the data. The counts in each record are cumulative up to the date of the record.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-race-ethnicity-tracker/covid-19-race-ethnicity-tracker.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-race-ethnicity-tracker/covid-19-race-ethnicity-tracker.parquet');
```

### Category Breakdown by `Date`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Date
SELECT "Date", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-race-ethnicity-tracker/covid-19-race-ethnicity-tracker.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Date` | `double` | Publisher field `Date` (`DOUBLE`); no separate upstream field definition published. |
| `Cases_AmInd_AlaskNat` | `double` | A count of total Cases that identify as Native American/Alaskan Native by race and are non-Hispanic/Latino by ethnicity. |
| `Cases_Asian` | `double` | A count of total Cases that identify as Asian by race and are non-Hispanic/Latino by ethnicity. |
| `Cases_Black` | `double` | A count of total Cases that identify as Black by race and are non-Hispanic/Latino by ethnicity. |
| `Cases_White` | `double` | A count of total Cases that identify as White by race and are non-Hispanic/Latino by ethnicity. |
| `Cases_Hispanic` | `double` | A count of total Cases that identify as Hispanic/Latino by ethnicity. |
| `Cases_Other` | `double` | A count of total Cases that do not identify as an particular race or ethnicity. |
| `Deaths_AmInd_AlaskNat` | `double` | A count of total deaths that identify as Native American/Alaskan Native by race and are non-Hispanic/Latino by ethnicity. |
| `Deaths_Asian` | `double` | A count of total deaths that identify as Asian by race and are non-Hispanic/Latino by ethnicity. |
| `Deaths_Black` | `double` | A count of total deaths that identify as Black by race and are non-Hispanic/Latino by ethnicity. |
| `Deaths_White` | `double` | A count of total deaths that identify as White by race and are non-Hispanic/Latino by ethnicity. |
| `Deaths_Hispanic` | `double` | A count of total deaths that identify as Hispanic/Latino by ethnicity. |
| `Deaths_Other` | `double` | A count of total deaths that do not identify as an particular race or ethnicity. |
| `ObjectId` | `integer` | ArcGIS internal sequential object identifier. |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/maps/2b7dc468ec814983a45423a26864a48d_0](https://cosacovid-cosagis.hub.arcgis.com/maps/2b7dc468ec814983a45423a26864a48d_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
