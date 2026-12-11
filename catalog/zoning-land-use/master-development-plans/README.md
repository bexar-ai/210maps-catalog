# Master Development Plans (MDP)

**[Open in data browser](https://210maps.com/#/zoning-land-use/master-development-plans/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a geographic dataset of the Mater Development Plans (MDP). A MDP is required for any development of two or more phases. The agreement includes the location and widths of proposed streets, lots, blocks, floodplains and easement information.

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/master-development-plans/master-development-plans.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `MDPID` | `string` | Publisher field `MDPID` (`VARCHAR`); no separate upstream field definition published. |
| `MDPName` | `string` | Publisher field `MDPName` (`VARCHAR`); no separate upstream field definition published. |
| `AmendmentID` | `string` | Publisher field `AmendmentID` (`VARCHAR`); no separate upstream field definition published. |
| `Received` | `double` | Date Received (ArcGIS field `Received`). |
| `Accepted` | `double` | Date Accepted (ArcGIS field `Accepted`). |
| `Validity` | `string` | Coded values (2): `Yes`=Yes, `No`=No. |
| `PlattedArea` | `integer` | Publisher field `PlattedArea` (`INTEGER`); no separate upstream field definition published. |
| `GISRecorded` | `integer` | Publisher field `GISRecorded` (`INTEGER`); no separate upstream field definition published. |
| `Engineer` | `string` | Publisher field `Engineer` (`VARCHAR`); no separate upstream field definition published. |
| `Developer` | `string` | Publisher field `Developer` (`VARCHAR`); no separate upstream field definition published. |
| `Aquifer` | `integer` | Coded values (2): `Yes`=Yes, `No`=No. |
| `CCD` | `string` | Council District (ArcGIS field `CCD`). Coded values (21): `OCL`=Outside City Limits, `1`=1, `2`=2, `3`=3, `4`=4, `5`=5 (+15 more in AGENTS.md). |
| `Landuse` | `string` | Coded values (9): `Comm`=Commercial, `Comm/MF`=Commercial/MultiFamily, `Industrial`=Industrial, `MF`=MultiFamily, `Res`=Residential, `Res/Comm`=Residential/Commercial (+3 more in AGENTS.md). |
| `ResidentialLots` | `double` | Publisher field `ResidentialLots` (`DOUBLE`); no separate upstream field definition published. |
| `TotalAcres` | `double` | Publisher field `TotalAcres` (`DOUBLE`); no separate upstream field definition published. |
| `ResidentialAcres` | `double` | Publisher field `ResidentialAcres` (`DOUBLE`); no separate upstream field definition published. |
| `Multifamily` | `double` | Multifamily Acreage (ArcGIS field `Multifamily`). |
| `Commercial` | `double` | Commercial Acreage (ArcGIS field `Commercial`). |
| `Industrial` | `double` | Industrial Acreage (ArcGIS field `Industrial`). |
| `School` | `double` | School Acreage (ArcGIS field `School`). |
| `Park` | `double` | Park Acreage (ArcGIS field `Park`). |
| `Amenity` | `double` | Amenity Acreage (ArcGIS field `Amenity`). |
| `DocLink` | `integer` | Publisher field `DocLink` (`INTEGER`); no separate upstream field definition published. |
| `PUDLink` | `integer` | Publisher field `PUDLink` (`INTEGER`); no separate upstream field definition published. |
| `TIALink` | `integer` | Publisher field `TIALink` (`INTEGER`); no separate upstream field definition published. |
| `Year` | `integer` | Publisher field `Year` (`INTEGER`); no separate upstream field definition published. |
| `Completed` | `string` | Coded values (2): `Yes`=Yes, `No`=No. |
| `ExpirationDate` | `double` | Publisher field `ExpirationDate` (`DOUBLE`); no separate upstream field definition published. |
| `MDPLink` | `string` | MDP Link (ArcGIS field `MDPLink`). |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Screening base zoning classifications, special overlay districts (RIO, AHOD, MAOZ, MLOD, MPOD, Historic), and SA Tomorrow future land use designations.
- Analyzing development patterns, subdivision platting, and historic landmark distribution across San Antonio.

## Application Limitations & Inappropriate Uses

- Not a binding zoning verification letter; official zoning status must be confirmed with the Development Services Department and governing City Council ordinances.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/b4fd8c22e02e48dbb458935ba0916959_0](https://opendata-cosagis.opendata.arcgis.com/datasets/b4fd8c22e02e48dbb458935ba0916959_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [DSD Unified Development Code (UDC)](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/UDC) — Official DSD page for Chapter 35 Unified Development Code
- [DSD Zoning](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/Zoning) — Official zoning overview cited directly in CoSA Zoning FeatureServer metadata
- [DSD Codes & Ordinances](https://www.sa.gov/Directory/Departments/DSD/Codes-Ordinances) — Index of municipal building, fire, sign, and UDC Chapter 35 ordinances (links to Municode)
- [DSD Zoning Commission](https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Zoning-Commission) — Zoning Commission board and case information
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
