# Bexar County Census Tracts — Equity Variables

**[Open in data browser](https://210maps.com/#/economy-demographics/census-tracts-equity-variables/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Bexar County Census Tracts enriched with City of San Antonio Equity Atlas demographic and socioeconomic indicators.

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/census-tracts-equity-variables/census-tracts-equity-variables.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/census-tracts-equity-variables/census-tracts-equity-variables.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/census-tracts-equity-variables/census-tracts-equity-variables.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `GEOID` | `string` | GEO ID (ArcGIS field `GEOID`). |
| `NAME` | `string` | Publisher field `NAME` (`VARCHAR`); no separate upstream field definition published. |
| `State` | `string` | Publisher field `State` (`VARCHAR`); no separate upstream field definition published. |
| `County` | `string` | Publisher field `County` (`VARCHAR`); no separate upstream field definition published. |
| `PEOPLE_OF_COLOR` | `integer` | People of Color (ArcGIS field `PEOPLE_OF_COLOR`). |
| `PEOPLE_OF_COLOR_RANK` | `integer` | PEOPLE OF COLOR RANK (ArcGIS field `PEOPLE_OF_COLOR_RANK`). |
| `MED_HSHLD_INCOME` | `double` | Median Household Income (ArcGIS field `MED_HSHLD_INCOME`). |
| `MEDIAN_HOUSEHOLD_INCOME_RANK` | `double` | MEDIAN HOUSEHOLD INCOME RANK (ArcGIS field `MEDIAN_HOUSEHOLD_INCOME_RANK`). |
| `EDU_LESS_THAN_HS_GRAD` | `integer` | Edu Less Than HS Grad (ArcGIS field `EDU_LESS_THAN_HS_GRAD`). |
| `EDU_LESS_THAN_HS_GRAD_RANK` | `integer` | EDU LESS THAN HS GRAD RANK (ArcGIS field `EDU_LESS_THAN_HS_GRAD_RANK`). |
| `SPEAK_NOT_ENGLISH` | `integer` | Speak Other Than English (ArcGIS field `SPEAK_NOT_ENGLISH`). |
| `SPEAK_OTHER_THAN_ENGLISH_RANK` | `integer` | SPEAK OTHER THAN ENGLISH RANK (ArcGIS field `SPEAK_OTHER_THAN_ENGLISH_RANK`). |
| `OVERALL_EQUITY_SCORE` | `double` | Overall Equity Score (ArcGIS field `OVERALL_EQUITY_SCORE`). |
| `MALE_POPULATION` | `integer` | Male Population (ArcGIS field `MALE_POPULATION`). |
| `FEMALE_POPULATION` | `integer` | Female Population (ArcGIS field `FEMALE_POPULATION`). |
| `Population_5_plus` | `integer` | Population 5+ (ArcGIS field `Population_5_plus`). |
| `POPULATION_LESS_THAN_18` | `integer` | Population < 18 (ArcGIS field `POPULATION_LESS_THAN_18`). |
| `Population_18_plus` | `integer` | Population 18+ (ArcGIS field `Population_18_plus`). |
| `Population_65_plus` | `integer` | Population 65+ (ArcGIS field `Population_65_plus`). |
| `Population_65_plus_sc` | `integer` | Population 65+ Score (ArcGIS field `Population_65_plus_sc`). |
| `total_population` | `integer` | Total Population (ArcGIS field `total_population`). |
| `total_population_sc` | `integer` | Total Population Score (ArcGIS field `total_population_sc`). |
| `Population_w_dis` | `integer` | Population w/ Disability (ArcGIS field `Population_w_dis`). |
| `Population_w_dis_sc` | `integer` | Population w/ Disability Score (ArcGIS field `Population_w_dis_sc`). |
| `insurance_cov` | `integer` | Population w/ No Health Insurance Coverage (ArcGIS field `insurance_cov`). |
| `insurance_cov_sc` | `integer` | Insurance Coverage Score (ArcGIS field `insurance_cov_sc`). |
| `household` | `integer` | Total Households (ArcGIS field `household`). |
| `households_sc` | `integer` | Households Score (ArcGIS field `households_sc`). |
| `population_bel_pov` | `integer` | Population Below Poverty (ArcGIS field `population_bel_pov`). |
| `population_bel_pov_sc` | `integer` | Population Below Poverty Score (ArcGIS field `population_bel_pov_sc`). |
| `uhi_rank` | `double` | UHI Rank (ArcGIS field `uhi_rank`). |
| `uhi_score` | `double` | UHI Score (ArcGIS field `uhi_score`). |
| `tract_description` | `string` | Description (ArcGIS field `tract_description`). |
| `Percent_PeopleOfColor` | `double` | % People of Color (ArcGIS field `Percent_PeopleOfColor`). |
| `Percent_LessThanHS` | `double` | % Less than HS (ArcGIS field `Percent_LessThanHS`). |
| `Percent_NoEnglish` | `double` | % No English (ArcGIS field `Percent_NoEnglish`). |
| `Percent_Over65` | `double` | % Pop 65+ (ArcGIS field `Percent_Over65`). |
| `Percent_Disability` | `double` | % Disability (ArcGIS field `Percent_Disability`). |
| `Percent_NoInsurance` | `double` | % No Insurance (ArcGIS field `Percent_NoInsurance`). |
| `Percent_BelowPovery` | `double` | % Poverty (ArcGIS field `Percent_BelowPovery`). |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `UHI` | `double` | Publisher field `UHI` (`DOUBLE`); no separate upstream field definition published. |
| `UTFV` | `double` | Publisher field `UTFV` (`DOUBLE`); no separate upstream field definition published. |
| `HV` | `double` | Publisher field `HV` (`DOUBLE`); no separate upstream field definition published. |
| `UTFV_Rank` | `double` | Publisher field `UTFV_Rank` (`DOUBLE`); no separate upstream field definition published. |
| `UTFV_Tract_sc` | `integer` | Publisher field `UTFV_Tract_sc` (`INTEGER`); no separate upstream field definition published. |
| `HV_Tract_sc` | `integer` | Publisher field `HV_Tract_sc` (`INTEGER`); no separate upstream field definition published. |
| `UHI_BlockGroup` | `double` | Publisher field `UHI_BlockGroup` (`DOUBLE`); no separate upstream field definition published. |
| `CensusTractName` | `string` | Publisher field `CensusTractName` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.

## Application Limitations & Inappropriate Uses

- Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/CensusTracts_EquityVariables/FeatureServer/86](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/CensusTracts_EquityVariables/FeatureServer/86)
- **Producer:** City of San Antonio Office of Equity / CoSA GIS
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
- [SA Tomorrow Adopted Sub-Area Plans](https://www.sa.gov/Directory/Departments/Planning/Adopted-Plans/SA-Tomorrow-Sub-Area-Plans) — Backs SATomorrowSubAreaPlans GIS layer
- [SA Tomorrow Official Portal](https://satomorrow.com/) — Dedicated SA Tomorrow planning site
- [SA Tomorrow Comprehensive Plan](https://sacompplan.com/) — Adopted SA Tomorrow Comprehensive Plan text and future land use framework
- [Office of Management & Budget (OMB)](https://www.sa.gov/Directory/Departments/OMB) — City budget & Capital Improvements Program (applies Budget Equity Tool)
