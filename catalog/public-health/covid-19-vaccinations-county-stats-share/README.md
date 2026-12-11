# COVID-19 County Vaccination Time Series

**[Open in data browser](https://210maps.com/#/public-health/covid-19-vaccinations-county-stats-share/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This table contains the data of individuals that have been vaccinated in Bexar County by age group, gender, race/ethnicity, and is updated weekly by the San Antonio Metropolitan Health District. Starting November 9th, 2022, "Boosted" changed from meaning a single booster dose to receiving a bivalent booster dose.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet');
```

### Category Breakdown by `Category`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Category
SELECT "Category", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Category` | `string` | Publisher field `Category` (`VARCHAR`); no separate upstream field definition published. |
| `Category_Description` | `string` | Publisher field `Category_Description` (`VARCHAR`); no separate upstream field definition published. |
| `General_Population` | `double` | Publisher field `General_Population` (`DOUBLE`); no separate upstream field definition published. |
| `At_Least_One_Dose` | `integer` | Publisher field `At_Least_One_Dose` (`BIGINT`); no separate upstream field definition published. |
| `Fully_Vaccinated` | `integer` | Publisher field `Fully_Vaccinated` (`BIGINT`); no separate upstream field definition published. |
| `Boosted` | `string` | Publisher field `Boosted` (`VARCHAR`); no separate upstream field definition published. |
| `Note` | `string` | Publisher field `Note` (`VARCHAR`); no separate upstream field definition published. |
| `Date` | `integer` | Publisher field `Date` (`BIGINT`); no separate upstream field definition published. |
| `ObjectId` | `integer` | ArcGIS internal sequential object identifier. |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/maps/6f2b55e8a809403a817025adf84e01d1_0](https://cosacovid-cosagis.hub.arcgis.com/maps/6f2b55e8a809403a817025adf84e01d1_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
