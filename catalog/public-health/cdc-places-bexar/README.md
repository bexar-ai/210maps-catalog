# CDC PLACES Chronic Disease & Health Indicators by Tract (Bexar County, 2025)

**[Open in data browser](https://210maps.com/#/public-health/cdc-places-bexar/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

CDC PLACES 2025 Release small-area model-based health estimates joined to all 375 Bexar County Census tracts (US Census TIGERweb). Pivots all 33 crude-prevalence adult indicators wide per tract across Health Outcomes (diabetes, obesity, high blood pressure, asthma, depression, COPD, heart disease, stroke, cancer), Prevention (uninsured adults, annual checkups, dental visits, cancer screenings), Health Risk Behaviors (smoking, physical inactivity, binge drinking, short sleep), Health Status, and Disability.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/cdc-places-bexar/cdc-places-bexar.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `GEOID` | `string` | 11-digit Census tract FIPS code (`48029...`). |
| `NAME` | `string` | Census tract display name. |
| `TRACT` | `string` | Six-digit Census tract code. |
| `AREALAND` | `integer` | Tract land area in square meters (US Census TIGERweb). |
| `AREAWATER` | `integer` | Tract water area in square meters (US Census TIGERweb). |
| `total_population` | `double` | 2020 Census total resident population reported by CDC PLACES. |
| `total_pop_18plus` | `double` | Adult resident population aged >=18 years reported by CDC PLACES. |
| `access2_pct` | `double` | Current lack of health insurance among adults aged 18-64 years — crude prevalence (%) [Prevention, BRFSS 2023, CDC PLACES 2025 release]. |
| `arthritis_pct` | `double` | Arthritis among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `binge_pct` | `double` | Binge drinking among adults — crude prevalence (%) [Health Risk Behaviors, BRFSS 2023, CDC PLACES 2025 release]. |
| `bphigh_pct` | `double` | High blood pressure among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `bpmed_pct` | `double` | Taking medicine to control high blood pressure among adults with high blood pressure — crude prevalence (%) [Prevention, BRFSS 2023, CDC PLACES 2025 release]. |
| `cancer_pct` | `double` | Cancer (non-skin) or melanoma among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `casthma_pct` | `double` | Current asthma among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `chd_pct` | `double` | Coronary heart disease among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `checkup_pct` | `double` | Visits to doctor for routine checkup within the past year among adults — crude prevalence (%) [Prevention, BRFSS 2023, CDC PLACES 2025 release]. |
| `cholscreen_pct` | `double` | Cholesterol screening among adults — crude prevalence (%) [Prevention, BRFSS 2023, CDC PLACES 2025 release]. |
| `cognition_pct` | `double` | Cognitive disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `colon_screen_pct` | `double` | Colorectal cancer screening among adults aged 45–75 years — crude prevalence (%) [Prevention, BRFSS 2022, CDC PLACES 2025 release]. |
| `copd_pct` | `double` | Chronic obstructive pulmonary disease among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `csmoking_pct` | `double` | Current cigarette smoking among adults — crude prevalence (%) [Health Risk Behaviors, BRFSS 2023, CDC PLACES 2025 release]. |
| `dental_pct` | `double` | Visited dentist or dental clinic in the past year among adults — crude prevalence (%) [Prevention, BRFSS 2022, CDC PLACES 2025 release]. |
| `depression_pct` | `double` | Depression among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `diabetes_pct` | `double` | Diagnosed diabetes among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `disability_pct` | `double` | Any disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `ghlth_pct` | `double` | Fair or poor self-rated health status among adults — crude prevalence (%) [Health Status, BRFSS 2023, CDC PLACES 2025 release]. |
| `hearing_pct` | `double` | Hearing disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `highchol_pct` | `double` | High cholesterol among adults who have ever been screened — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `indeplive_pct` | `double` | Independent living disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `lpa_pct` | `double` | No leisure-time physical activity among adults — crude prevalence (%) [Health Risk Behaviors, BRFSS 2023, CDC PLACES 2025 release]. |
| `mammouse_pct` | `double` | Mammography use among women aged 50-74 years — crude prevalence (%) [Prevention, BRFSS 2022, CDC PLACES 2025 release]. |
| `mhlth_pct` | `double` | Frequent mental distress among adults — crude prevalence (%) [Health Status, BRFSS 2023, CDC PLACES 2025 release]. |
| `mobility_pct` | `double` | Mobility disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `obesity_pct` | `double` | Obesity among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `phlth_pct` | `double` | Frequent physical distress among adults — crude prevalence (%) [Health Status, BRFSS 2023, CDC PLACES 2025 release]. |
| `selfcare_pct` | `double` | Self-care disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `sleep_pct` | `double` | Short sleep duration among adults — crude prevalence (%) [Health Risk Behaviors, BRFSS 2022, CDC PLACES 2025 release]. |
| `stroke_pct` | `double` | Stroke among adults — crude prevalence (%) [Health Outcomes, BRFSS 2023, CDC PLACES 2025 release]. |
| `teethlost_pct` | `double` | All teeth lost among adults aged >=65 years — crude prevalence (%) [Health Outcomes, BRFSS 2022, CDC PLACES 2025 release]. |
| `vision_pct` | `double` | Vision disability among adults — crude prevalence (%) [Disability, BRFSS 2023, CDC PLACES 2025 release]. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping neighborhood disparities in chronic disease (`diabetes_pct`, `obesity_pct`, `casthma_pct`), mental distress (`mhlth_pct`), and uninsured adults (`access2_pct`) across Bexar County.
- Correlating tract health outcomes with heat/tree canopy, food access, broadband, and housing cost burden.

## Application Limitations & Inappropriate Uses

- CDC PLACES values are multilevel regression and poststratification (MRP) small-area estimates modeled from BRFSS survey data, not direct tract-level clinical surveillance counts.
- Four unpopulated/special-use Bexar tracts (e.g., airports/military installations) have null CDC PLACES estimates and are retained as polygons for map continuity.

## Known Biases, Caveats & Data Preparation

- Pivoted 12,243 rows from `data.cdc.gov/resource/cwsq-ngmh.json` (`countyfips='48029'`, 371 populated tracts × 33 crude-prevalence measures) onto 375 US Census TIGERweb Bexar County tracts (`STATE='48' AND COUNTY='029'`).

## Official References & Provenance

- **Authoritative source page:** [https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh](https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh)
- **Producer:** [Centers for Disease Control and Prevention (CDC)](https://www.cdc.gov/places/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
