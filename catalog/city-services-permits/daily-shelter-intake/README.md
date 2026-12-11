# Animal Care Services Daily Shelter Intake

**[Open in data browser](https://210maps.com/#/city-services-permits/daily-shelter-intake/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Performance Measures show the most recent data on critical metrics relevant to services and operations at the City of San Antonio. It shows the City's response to community challenges. This data helps residents stay informed how their tax dollars are being spent. It also lets residents monitor the effectiveness of various City programs.

Published by City of San Antonio Animal Care Services (ACS) recording daily shelter animal intake and outcome counts. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet');
```

### Category Breakdown by `Metric_Title`

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Metric_Title
SELECT "Metric_Title", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/daily-shelter-intake/daily-shelter-intake.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Metric_Title` | `string` | Publisher field `Metric_Title` (`VARCHAR`); no separate upstream field definition published. |
| `Metric_Description` | `string` | Publisher field `Metric_Description` (`VARCHAR`); no separate upstream field definition published. |
| `Metric_Date` | `datetime` | Publisher field `Metric_Date` (`DATE`); no separate upstream field definition published. |
| `Actual_Value` | `double` | Publisher field `Actual_Value` (`DOUBLE`); no separate upstream field definition published. |
| `Performance_Target` | `double` | Publisher field `Performance_Target` (`DOUBLE`); no separate upstream field definition published. |
| `Total_Records` | `integer` | Publisher field `Total_Records` (`BIGINT`); no separate upstream field definition published. |
| `Performance_as_a_Percentage_of_Target` | `double` | Publisher field `Performance_as_a_Percentage_of_Target` (`DOUBLE`); no separate upstream field definition published. |
| `Frequency` | `string` | Publisher field `Frequency` (`VARCHAR`); no separate upstream field definition published. |
| `Group` | `string` | Publisher field `Group` (`VARCHAR`); no separate upstream field definition published. |

## Suggested Uses

- Tracking seasonal shelter intake trends, capacity pressure, and live-release outcomes at Animal Care Services.

## Application Limitations & Inappropriate Uses

- Aggregate daily intake totals cannot be used to track individual animals or verify real-time adoption availability.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/daily-shelter-intake](https://data.sanantonio.gov/dataset/daily-shelter-intake)
- **Producer:** City Services
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [Animal Care Services (ACS)](https://www.sa.gov/Directory/Departments/ACS) — Backs Daily Shelter Intake / Performance Measures dataset
