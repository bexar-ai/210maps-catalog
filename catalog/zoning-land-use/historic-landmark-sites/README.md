# Historic Landmark Sites

**[Open in data browser](https://210maps.com/#/zoning-land-use/historic-landmark-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Landmarks are resources that have been officially recognized by the City of San Antonio for their outstanding historical, cultural, architectural, or archaeological significance. There are currently over 1,500 designated landmarks in the city. In the past, landmark designation identified Historic Exceptional (HE) and Historic Significant (HS) landmarks. 2010 amendments to the City's Unified Development Code (UDC) include the consolidation of the two landmark designations into one Historic Landmark (HL) designation. Those resources previously designated as historic landmarks prior to the UDC Amendments of June 24, 2010, will continue to bear the words "historic, exceptional" (HE) or "historic, significant" (HS) in their zoning designation.

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `LandMarkId` | `string` | Publisher field `LandMarkId` (`VARCHAR`); no separate upstream field definition published. |
| `CommonName` | `string` | Publisher field `CommonName` (`VARCHAR`); no separate upstream field definition published. |
| `StreetNumber` | `string` | Publisher field `StreetNumber` (`VARCHAR`); no separate upstream field definition published. |
| `StreetName` | `string` | Publisher field `StreetName` (`VARCHAR`); no separate upstream field definition published. |
| `Designation` | `string` | Publisher field `Designation` (`VARCHAR`); no separate upstream field definition published. |
| `TaxAccountNumber` | `string` | Publisher field `TaxAccountNumber` (`VARCHAR`); no separate upstream field definition published. |
| `OwnerName` | `string` | Publisher field `OwnerName` (`VARCHAR`); no separate upstream field definition published. |
| `OwnerAddress` | `string` | Publisher field `OwnerAddress` (`VARCHAR`); no separate upstream field definition published. |
| `OwnerCity` | `string` | Publisher field `OwnerCity` (`VARCHAR`); no separate upstream field definition published. |
| `OwnerState` | `string` | Publisher field `OwnerState` (`VARCHAR`); no separate upstream field definition published. |
| `OwnerCountry` | `string` | Publisher field `OwnerCountry` (`VARCHAR`); no separate upstream field definition published. |
| `Zip` | `string` | Publisher field `Zip` (`VARCHAR`); no separate upstream field definition published. |
| `Legal` | `string` | Publisher field `Legal` (`VARCHAR`); no separate upstream field definition published. |
| `YearBuilt` | `string` | Publisher field `YearBuilt` (`VARCHAR`); no separate upstream field definition published. |
| `TxHistoricLandmark` | `string` | Publisher field `TxHistoricLandmark` (`VARCHAR`); no separate upstream field definition published. |
| `NationalRegistry` | `string` | Publisher field `NationalRegistry` (`VARCHAR`); no separate upstream field definition published. |
| `HistoricDistrictName` | `string` | Publisher field `HistoricDistrictName` (`VARCHAR`); no separate upstream field definition published. |
| `Ordinance` | `string` | Publisher field `Ordinance` (`VARCHAR`); no separate upstream field definition published. |
| `AreaAcres` | `double` | Publisher field `AreaAcres` (`DOUBLE`); no separate upstream field definition published. |
| `Type` | `string` | Publisher field `Type` (`VARCHAR`); no separate upstream field definition published. |
| `OverlayCode` | `string` | Coded values (42): `AHOD-1`=AHOD-1, `ERZD`=ERZD, `H`=H, `HL`=HL, `MAOZ-1`=MAOZ-1, `MAOZ-0`=MAOZ-0 (+36 more in AGENTS.md). |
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

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/f34008c57d7a447aa5741849fbc454c9_0](https://opendata-cosagis.opendata.arcgis.com/datasets/f34008c57d7a447aa5741849fbc454c9_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [DSD Unified Development Code (UDC)](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/UDC) — Official DSD page for Chapter 35 Unified Development Code
- [DSD Zoning](https://www.sa.gov/Directory/Departments/DSD/Constructing/Land-Development/Zoning) — Official zoning overview cited directly in CoSA Zoning FeatureServer metadata
- [DSD Codes & Ordinances](https://www.sa.gov/Directory/Departments/DSD/Codes-Ordinances) — Index of municipal building, fire, sign, and UDC Chapter 35 ordinances (links to Municode)
- [DSD Zoning Commission](https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Zoning-Commission) — Zoning Commission board and case information
- [Planning Department](https://www.sa.gov/Directory/Departments/Planning) — Long-range land use, Future Land Use, Sector Plans, Annexation, and SA Tomorrow
- [SA Tomorrow (sa.gov)](https://www.sa.gov/Directory/Departments/Planning/SA-Tomorrow) — Official sa.gov page for SA Tomorrow Comprehensive, Sustainability, and Multimodal Plans
