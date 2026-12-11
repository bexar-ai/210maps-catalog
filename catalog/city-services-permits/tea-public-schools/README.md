# Texas Education Agency Public & Charter Schools (Bexar County)

**[Open in data browser](https://210maps.com/#/city-services-permits/tea-public-schools/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded public and charter school campuses in Bexar County published by the Texas Education Agency (TEA) for the 2023–2024 school year. Includes campus and district names, school types (elementary, middle, high, charter), grade spans, addresses, and administrative identifiers.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-public-schools/tea-public-schools.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ObjectID` | `integer` | ArcGIS internal sequential object identifier. |
| `USER_County_Number` | `string` | County Number (upstream field `USER_County_Number`). |
| `USER_County_Name` | `string` | County Name (upstream field `USER_County_Name`). |
| `USER_ESC_Region_Served` | `string` | ESC Region Served (upstream field `USER_ESC_Region_Served`). |
| `USER_ESC_Region_PEIMS` | `string` | ESC Region PEIMS (upstream field `USER_ESC_Region_PEIMS`). |
| `USER_ESC_Region_Geographic` | `string` | ESC Region Geographic (upstream field `USER_ESC_Region_Geographic`). |
| `USER_District_Number` | `string` | District Number (upstream field `USER_District_Number`). |
| `USER_District_Name` | `string` | District Name (upstream field `USER_District_Name`). |
| `USER_District_Type` | `string` | District Type (upstream field `USER_District_Type`). |
| `USER_NCES_District_ID` | `string` | NCES District ID (upstream field `USER_NCES_District_ID`). |
| `USER_District_Street_Address` | `string` | District Street Address (upstream field `USER_District_Street_Address`). |
| `USER_District_City` | `string` | District City (upstream field `USER_District_City`). |
| `USER_District_State` | `string` | District State (upstream field `USER_District_State`). |
| `USER_District_Zip` | `string` | District Zip (upstream field `USER_District_Zip`). |
| `USER_District_Site_Street_Addre` | `string` | District Site Street Address (upstream field `USER_District_Site_Street_Addre`). |
| `USER_District_Site_City` | `string` | District Site City (upstream field `USER_District_Site_City`). |
| `USER_District_Site_State` | `string` | District Site State (upstream field `USER_District_Site_State`). |
| `USER_District_Site_Zip` | `string` | District Site Zip (upstream field `USER_District_Site_Zip`). |
| `USER_District_Phone` | `string` | District Phone (upstream field `USER_District_Phone`). |
| `USER_District_Fax` | `string` | District Fax (upstream field `USER_District_Fax`). |
| `USER_District_Email_Address` | `string` | District Email Address (upstream field `USER_District_Email_Address`). |
| `USER_District_Web_Page_Address` | `string` | District Web Page Address (upstream field `USER_District_Web_Page_Address`). |
| `USER_District_Superintendent` | `string` | District Superintendent (upstream field `USER_District_Superintendent`). |
| `USER_District_Enrollment_as_of_` | `integer` | District Enrollment as of Oct 2023 (upstream field `USER_District_Enrollment_as_of_`). |
| `USER_School_Number` | `string` | School Number (upstream field `USER_School_Number`). |
| `USER_School_Name` | `string` | School Name (upstream field `USER_School_Name`). |
| `USER_Instruction_Type` | `string` | Instruction Type (upstream field `USER_Instruction_Type`). |
| `USER_Charter_Type` | `string` | Charter Type (upstream field `USER_Charter_Type`). |
| `USER_AEA` | `string` | AEA (upstream field `USER_AEA`). |
| `USER_Magnet_Status` | `string` | Magnet Status (upstream field `USER_Magnet_Status`). |
| `USER_Residential_Facility` | `string` | Residential Facility (upstream field `USER_Residential_Facility`). |
| `USER_NCES_School_ID` | `string` | NCES School ID (upstream field `USER_NCES_School_ID`). |
| `USER_School_Street_Address` | `string` | School Street Address (upstream field `USER_School_Street_Address`). |
| `USER_School_City` | `string` | School City (upstream field `USER_School_City`). |
| `USER_School_State` | `string` | School State (upstream field `USER_School_State`). |
| `USER_School_Zip` | `string` | School Zip (upstream field `USER_School_Zip`). |
| `USER_School_Site_Street_Address` | `string` | School Site Street Address (upstream field `USER_School_Site_Street_Address`). |
| `USER_School_Site_City` | `string` | School Site City (upstream field `USER_School_Site_City`). |
| `USER_School_Site_State` | `string` | School Site State (upstream field `USER_School_Site_State`). |
| `USER_School_Site_Zip` | `string` | School Site Zip (upstream field `USER_School_Site_Zip`). |
| `USER_School_Phone` | `string` | School Phone (upstream field `USER_School_Phone`). |
| `USER_School_Fax` | `string` | School Fax (upstream field `USER_School_Fax`). |
| `USER_School_Email_Address` | `string` | School Email Address (upstream field `USER_School_Email_Address`). |
| `USER_School_Web_Page_Address` | `string` | School Web Page Address (upstream field `USER_School_Web_Page_Address`). |
| `USER_School_Principal` | `string` | School Principal (upstream field `USER_School_Principal`). |
| `USER_Grade_Range` | `string` | Grade Range (upstream field `USER_Grade_Range`). |
| `USER_School_Enrollment_as_of_Oc` | `integer` | School Enrollment as of Oct 2023 (upstream field `USER_School_Enrollment_as_of_Oc`). |
| `USER_School_Status` | `string` | School Status (upstream field `USER_School_Status`). |
| `USER_School_Status_Date` | `string` | School Status Date (upstream field `USER_School_Status_Date`). |
| `USER_Update_Date` | `string` | Update Date (upstream field `USER_Update_Date`). |
| `School_Type` | `string` | School Type (upstream field `School_Type`). |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Analyzing school proximity to sidewalks, Vision Zero corridors, school zones, parks, and VIA transit routes.
- Joining campus IDs with TEA accountability ratings, enrollment, and district demographic tables.

## Application Limitations & Inappropriate Uses

- Reflects TEA's 2023–2024 active campus directory; newly opened, consolidated, or closed campuses after that school year are not reflected.
- Private schools are not included in TEA's public school campus layer.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County (`USER_County_Name LIKE '%BEXAR%'`) from TEA's statewide `Schools_2023_to_2024` FeatureServer; redundant ArcGIS geocoder metadata columns trimmed while retaining all substantive TEA campus attributes.

## Official References & Provenance

- **Authoritative source page:** [https://schoolsdata2-tea-texas.opendata.arcgis.com/](https://schoolsdata2-tea-texas.opendata.arcgis.com/)
- **Producer:** [Texas Education Agency (TEA)](https://schoolsdata2-tea-texas.opendata.arcgis.com/)
- **License / Terms:** `other` ([Texas Education Agency Open Data](https://tea.texas.gov/))
