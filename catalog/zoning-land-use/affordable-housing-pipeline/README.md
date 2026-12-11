# Neighborhood & Housing Services (NHSD) Affordable Housing Pipeline

**[Open in data browser](https://210maps.com/#/zoning-land-use/affordable-housing-pipeline/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded affordable housing projects and strategic housing implementation pipeline tracked by the City of San Antonio Neighborhood and Housing Services Department (`NHSDPipeline_Geocoded_PROD`). Documents project locations, funding programs, unit counts, affordability tiers, and development status.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/affordable-housing-pipeline/affordable-housing-pipeline.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `RecordNumber` | `double` | Upstream field `RecordNumber` (`DOUBLE`); no separate upstream field definition published. |
| `Last_Update_Date` | `string` | Upstream field `Last_Update_Date` (`VARCHAR`); no separate upstream field definition published. |
| `Lastest_Contributor` | `string` | Upstream field `Lastest_Contributor` (`VARCHAR`); no separate upstream field definition published. |
| `Development_Name` | `string` | Upstream field `Development_Name` (`VARCHAR`); no separate upstream field definition published. |
| `Developer` | `string` | Upstream field `Developer` (`VARCHAR`); no separate upstream field definition published. |
| `Development_Type` | `string` | Upstream field `Development_Type` (`VARCHAR`); no separate upstream field definition published. |
| `Tenure_Type` | `string` | Upstream field `Tenure_Type` (`VARCHAR`); no separate upstream field definition published. |
| `Category` | `string` | Upstream field `Category` (`VARCHAR`); no separate upstream field definition published. |
| `FY_Added` | `integer` | Upstream field `FY_Added` (`BIGINT`); no separate upstream field definition published. |
| `FY_In_Pre_Pipeline` | `integer` | Upstream field `FY_In_Pre_Pipeline` (`BIGINT`); no separate upstream field definition published. |
| `FY_In_Pipeline` | `integer` | Upstream field `FY_In_Pipeline` (`BIGINT`); no separate upstream field definition published. |
| `FY_In_Construction` | `string` | Upstream field `FY_In_Construction` (`VARCHAR`); no separate upstream field definition published. |
| `FY_Completed` | `integer` | Upstream field `FY_Completed` (`BIGINT`); no separate upstream field definition published. |
| `FY_Cancelled` | `integer` | Upstream field `FY_Cancelled` (`BIGINT`); no separate upstream field definition published. |
| `Address` | `string` | Upstream field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `City` | `string` | Upstream field `City` (`VARCHAR`); no separate upstream field definition published. |
| `State` | `string` | Upstream field `State` (`VARCHAR`); no separate upstream field definition published. |
| `Zip` | `double` | Upstream field `Zip` (`DOUBLE`); no separate upstream field definition published. |
| `Council_Dist` | `integer` | Upstream field `Council_Dist` (`BIGINT`); no separate upstream field definition published. |
| `Full_Address` | `string` | Upstream field `Full_Address` (`VARCHAR`); no separate upstream field definition published. |
| `Total_Units` | `integer` | Upstream field `Total_Units` (`BIGINT`); no separate upstream field definition published. |
| `Num_Affordable_Units` | `integer` | Upstream field `Num_Affordable_Units` (`BIGINT`); no separate upstream field definition published. |
| `F30_Perct_AMI_And_Below` | `integer` | 30_Perct_AMI_And_Below (upstream field `F30_Perct_AMI_And_Below`). |
| `F50_Perct_AMI_And_Below` | `integer` | 50_Perct_AMI_And_Below (upstream field `F50_Perct_AMI_And_Below`). |
| `F60_Perct_AMI_And_Below` | `integer` | 60_Perct_AMI_And_Below (upstream field `F60_Perct_AMI_And_Below`). |
| `F80_Perct_AMI_And_Below` | `integer` | 80_Perct_AMI_And_Below (upstream field `F80_Perct_AMI_And_Below`). |
| `F100_Perct_AMI_And_Below` | `integer` | 100_Perct_AMI_And_Below (upstream field `F100_Perct_AMI_And_Below`). |
| `F120_Perct_AMI_And_Below` | `integer` | 120_Perct_AMI_And_Below (upstream field `F120_Perct_AMI_And_Below`). |
| `Market_Rate` | `integer` | Upstream field `Market_Rate` (`BIGINT`); no separate upstream field definition published. |
| `PSH` | `integer` | Upstream field `PSH` (`BIGINT`); no separate upstream field definition published. |
| `Perct_Affordable_Units` | `double` | Upstream field `Perct_Affordable_Units` (`DOUBLE`); no separate upstream field definition published. |
| `Studio` | `integer` | Upstream field `Studio` (`BIGINT`); no separate upstream field definition published. |
| `One_Bedroom` | `integer` | Upstream field `One_Bedroom` (`BIGINT`); no separate upstream field definition published. |
| `Two_Bedroom` | `integer` | Upstream field `Two_Bedroom` (`BIGINT`); no separate upstream field definition published. |
| `Three_Bedroom` | `integer` | Upstream field `Three_Bedroom` (`BIGINT`); no separate upstream field definition published. |
| `Four_Or_More_Bedroom` | `integer` | Upstream field `Four_Or_More_Bedroom` (`BIGINT`); no separate upstream field definition published. |
| `Target_Pop` | `string` | Upstream field `Target_Pop` (`VARCHAR`); no separate upstream field definition published. |
| `Affordable_Convenants_Exp_Yr` | `string` | Upstream field `Affordable_Convenants_Exp_Yr` (`VARCHAR`); no separate upstream field definition published. |
| `Regional_Center` | `string` | Upstream field `Regional_Center` (`VARCHAR`); no separate upstream field definition published. |
| `TIRZ_Name` | `string` | Upstream field `TIRZ_Name` (`VARCHAR`); no separate upstream field definition published. |
| `Est_Year_Complete` | `string` | Upstream field `Est_Year_Complete` (`VARCHAR`); no separate upstream field definition published. |
| `First_Fund_Award_Date_Yr` | `string` | Upstream field `First_Fund_Award_Date_Yr` (`VARCHAR`); no separate upstream field definition published. |
| `Total_Project_Cost` | `double` | Upstream field `Total_Project_Cost` (`DOUBLE`); no separate upstream field definition published. |
| `Total_Investment` | `double` | Upstream field `Total_Investment` (`DOUBLE`); no separate upstream field definition published. |
| `Major_Rehab` | `integer` | Upstream field `Major_Rehab` (`BIGINT`); no separate upstream field definition published. |
| `Minor_Rehab` | `integer` | Upstream field `Minor_Rehab` (`BIGINT`); no separate upstream field definition published. |
| `Under_1_Roof` | `integer` | Upstream field `Under_1_Roof` (`BIGINT`); no separate upstream field definition published. |
| `Minor_Home_Repair` | `integer` | Upstream field `Minor_Home_Repair` (`BIGINT`); no separate upstream field definition published. |
| `SA_Green_And_Healthy_Homes` | `double` | Upstream field `SA_Green_And_Healthy_Homes` (`DOUBLE`); no separate upstream field definition published. |
| `Bond_Home_Rehab` | `double` | Upstream field `Bond_Home_Rehab` (`DOUBLE`); no separate upstream field definition published. |
| `Rehaborama` | `integer` | Upstream field `Rehaborama` (`BIGINT`); no separate upstream field definition published. |
| `SAAH` | `double` | Upstream field `SAAH` (`DOUBLE`); no separate upstream field definition published. |
| `RenewSA` | `integer` | Upstream field `RenewSA` (`BIGINT`); no separate upstream field definition published. |
| `CDBG` | `double` | Upstream field `CDBG` (`DOUBLE`); no separate upstream field definition published. |
| `HOME` | `string` | Upstream field `HOME` (`VARCHAR`); no separate upstream field definition published. |
| `F2022_City_Bond_Funds` | `double` | 2022_City_Bond_Funds (upstream field `F2022_City_Bond_Funds`). |
| `NIB` | `string` | Upstream field `NIB` (`VARCHAR`); no separate upstream field definition published. |
| `TIRZ` | `string` | Upstream field `TIRZ` (`VARCHAR`); no separate upstream field definition published. |
| `CCDO_Loans` | `string` | Upstream field `CCDO_Loans` (`VARCHAR`); no separate upstream field definition published. |
| `SAWS_Fee_Waiver` | `string` | Upstream field `SAWS_Fee_Waiver` (`VARCHAR`); no separate upstream field definition published. |
| `City_Fee_Waiver_Program` | `string` | Upstream field `City_Fee_Waiver_Program` (`VARCHAR`); no separate upstream field definition published. |
| `CCDO_Tax_Exemption` | `string` | Upstream field `CCDO_Tax_Exemption` (`VARCHAR`); no separate upstream field definition published. |
| `HUD_221_D_4` | `string` | Upstream field `HUD_221_D_4` (`VARCHAR`); no separate upstream field definition published. |
| `PFC_Loan_Amt` | `string` | Upstream field `PFC_Loan_Amt` (`VARCHAR`); no separate upstream field definition published. |
| `PFC_Funding_Contrib_Amt` | `string` | Upstream field `PFC_Funding_Contrib_Amt` (`VARCHAR`); no separate upstream field definition published. |
| `Other_Funding_Amt` | `string` | Upstream field `Other_Funding_Amt` (`VARCHAR`); no separate upstream field definition published. |
| `Historic_Tax_Credit_Amt` | `string` | Upstream field `Historic_Tax_Credit_Amt` (`VARCHAR`); no separate upstream field definition published. |
| `SAHT_4Perct_Bonds` | `string` | Upstream field `SAHT_4Perct_Bonds` (`VARCHAR`); no separate upstream field definition published. |
| `LIHTC_Amt` | `integer` | Upstream field `LIHTC_Amt` (`BIGINT`); no separate upstream field definition published. |
| `LIHTC_Perct` | `string` | Upstream field `LIHTC_Perct` (`VARCHAR`); no separate upstream field definition published. |
| `LIHTC_Award_Yr` | `string` | Upstream field `LIHTC_Award_Yr` (`VARCHAR`); no separate upstream field definition published. |
| `PFC_Org` | `string` | Upstream field `PFC_Org` (`VARCHAR`); no separate upstream field definition published. |
| `PFC_Award_Date` | `string` | Upstream field `PFC_Award_Date` (`VARCHAR`); no separate upstream field definition published. |
| `CCDO_Award_Date` | `string` | Upstream field `CCDO_Award_Date` (`VARCHAR`); no separate upstream field definition published. |
| `Project_Note` | `string` | Upstream field `Project_Note` (`VARCHAR`); no separate upstream field definition published. |
| `SHIP_O_SHIP_R` | `string` | Upstream field `SHIP_O_SHIP_R` (`VARCHAR`); no separate upstream field definition published. |
| `x` | `integer` | Upstream field `x` (`INTEGER`); no separate upstream field definition published. |
| `y` | `integer` | Upstream field `y` (`INTEGER`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Tracking the geographic distribution of city-supported affordable housing investments across Council Districts and Equity Atlas tracts.
- Evaluating housing pipeline proximity to VIA transit corridors, public schools, and Opportunity Zones.

## Application Limitations & Inappropriate Uses

- Reflects projects tracked in NHSD's geocoded pipeline at the time of sync; pipeline funding amounts and completion dates are subject to change.

## Known Biases, Caveats & Data Preparation

- Mirrored from CoSA's public `NHSDPipeline_Geocoded_PROD` FeatureServer (`services.arcgis.com/g1fRTDLeMgspWrYp`).

## Official References & Provenance

- **Authoritative source page:** [https://www.sa.gov/Directory/Departments/NHSD](https://www.sa.gov/Directory/Departments/NHSD)
- **Producer:** [CoSA Neighborhood and Housing Services Department (NHSD)](https://www.sa.gov/Directory/Departments/NHSD)
- **License / Terms:** `other` ([City of San Antonio Privacy Policy, GIS Disclaimer, and Terms](https://www.sa.gov/Disclaimer))
