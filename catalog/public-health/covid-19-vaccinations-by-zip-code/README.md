# COVID-19 Vaccinations by ZIP Code

**[Open in data browser](https://210maps.com/#/public-health/covid-19-vaccinations-by-zip-code/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

BexarCountyZipCodes_EnrichClip.

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `ZIP_CODE` | `string` | 5-digit zip code as text. |
| `Positive` | `integer` | Reported COVID-19 positive case count by home address zip code. Jail and Nursing Home facilities are home addresses for inmates and patients/residents respectively. This data is reported by San Antonio Metropolitan Health District weekly. |
| `CasesP100000` | `double` | Reported COVID-19 positive case rate by zip code; Cases/100,000 population. The case rate is Case divided by the 2019 Population estimate, multiplied by 100,000. This data is reported by San Antonio Metropolitan Health District weekly. |
| `ZipInt` | `integer` | 5-digit zip code as an integer. |
| `ActiveCases` | `integer` | Active cases is an estimated figure derived from a calculation based on the Event date and Ever Hospitalized status of a case. For cases that are never Hospitalized they are considered active for 15 days after the Event Date. If a case has been hospitalized at any time it is considered active for 35 days after the Event Date. This data is reported by San Antonio Metropolitan Health District weekly. |
| `ActiveCaseRate` | `double` | Active Case Rate is an estimated figure derived from a calculation based on the Event date and Ever Hospitalized status of a case per 100,000 population. The rate is calculated by Active Cases divided by 2019 Total Population multiplied by 100,000. This data is reported by San Antonio Metropolitan Health District weekly. |
| `TotPop2020` | `integer` | 2020 Total Population (ArcGIS field `TotPop2020`). |
| `NC_CaseScore` | `integer` | Non Congregate Case Score (ArcGIS field `NC_CaseScore`). |
| `NC_DeathScore` | `integer` | Non Congregate Death Score (ArcGIS field `NC_DeathScore`). |
| `OverallCoVIDScore` | `integer` | Overall CoVID Score (ArcGIS field `OverallCoVIDScore`). |
| `AtLeast1Dose` | `integer` | At Least One Dose (ArcGIS field `AtLeast1Dose`). |
| `AtLeast1DoseRate` | `double` | At Least One Dose Rate (ArcGIS field `AtLeast1DoseRate`). |
| `FullyVaccinated` | `integer` | Fully Vaccinated (ArcGIS field `FullyVaccinated`). |
| `FullyVaccinatedRate` | `double` | Fully Vaccinated Rate (ArcGIS field `FullyVaccinatedRate`). |
| `Pop5Plus` | `integer` | Population (5+) (ArcGIS field `Pop5Plus`). |
| `TotPop2021` | `integer` | 2021 Total Population (ArcGIS field `TotPop2021`). |
| `Boosted` | `integer` | Publisher field `Boosted` (`INTEGER`); no separate upstream field definition published. |
| `BoostedRate` | `double` | Boosted Rate (ArcGIS field `BoostedRate`). |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).

## Application Limitations & Inappropriate Uses

- Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://cosacovid-cosagis.hub.arcgis.com/datasets/3e9237b58b9b49ddb34b13d39826c509_0](https://cosacovid-cosagis.hub.arcgis.com/datasets/3e9237b58b9b49ddb34b13d39826c509_0)
- **Producer:** COVID-19
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
