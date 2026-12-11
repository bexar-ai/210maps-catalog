# Office of Historic Preservation Vacant Buildings Registry

**[Open in data browser](https://210maps.com/#/zoning-land-use/vacant-buildings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Public parcel registry of registered vacant buildings maintained by the City of San Antonio Office of Historic Preservation (OHP) under San Antonio's Vacant Building Registration Program. Tracks registered vacant structures across downtown, historic districts, and targeted commercial corridors.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/vacant-buildings/vacant-buildings.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/vacant-buildings/vacant-buildings.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/vacant-buildings/vacant-buildings.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `PropID` | `integer` | Property ID (upstream field `PropID`). |
| `Situs` | `string` | Upstream field `Situs` (`VARCHAR`); no separate upstream field definition published. |
| `Owner_Name` | `string` | Owner Name (upstream field `Owner_Name`). |
| `addr_city` | `string` | Address City (upstream field `addr_city`). |
| `addr_state` | `string` | Address State (upstream field `addr_state`). |
| `country_cd` | `string` | Country Code (upstream field `country_cd`). |
| `zip` | `string` | Zip Code (upstream field `zip`). |
| `zip4` | `string` | Zip 4 (upstream field `zip4`). |
| `RegistrationStatus` | `string` | Registration Status (upstream field `RegistrationStatus`). |
| `Hse` | `double` | House Number (upstream field `Hse`). |
| `StreetName` | `string` | Street Name (upstream field `StreetName`). |
| `City` | `string` | Upstream field `City` (`VARCHAR`); no separate upstream field definition published. |
| `State` | `string` | Upstream field `State` (`VARCHAR`); no separate upstream field definition published. |
| `Zip_1` | `string` | Zip (upstream field `Zip_1`). |
| `BldgNumUnit` | `string` | Building Number/Unit (upstream field `BldgNumUnit`). |
| `SingleFamily` | `string` | Single Family (upstream field `SingleFamily`). |
| `Zone` | `integer` | Upstream field `Zone` (`BIGINT`); no separate upstream field definition published. |
| `ProgramArea` | `string` | Coded values (128): `TIRZB`=TIRZ Buffer, `HDB|TIRZB`=Historic District Buffer, TIRZ Buffer, `HD`=Historic District, `SBZ`=School Buffer, `HDB|NCD|NCDB`=HDB|NCD|NCDB (+123 more). |
| `HistoricDistrict` | `string` | Historic District (upstream field `HistoricDistrict`). |
| `CouncilDistrict` | `integer` | Council District (upstream field `CouncilDistrict`). |
| `MilitaryBase` | `string` | Military Base (upstream field `MilitaryBase`). |
| `HDB` | `string` | Upstream field `HDB` (`VARCHAR`); no separate upstream field definition published. |
| `NCD` | `string` | Upstream field `NCD` (`VARCHAR`); no separate upstream field definition published. |
| `NCDB` | `string` | Upstream field `NCDB` (`VARCHAR`); no separate upstream field definition published. |
| `TIRZ` | `string` | Upstream field `TIRZ` (`VARCHAR`); no separate upstream field definition published. |
| `TIRZB` | `string` | Upstream field `TIRZB` (`VARCHAR`); no separate upstream field definition published. |
| `py_owner_name` | `string` | Property Owner Name (upstream field `py_owner_name`). |
| `LatestInspectionDate` | `double` | Latest Inspection Date (upstream field `LatestInspectionDate`). |
| `TIER_VBP_Status` | `string` | TIER VBP Status (upstream field `TIER_VBP_Status`). |
| `DelinquentTaxAmount` | `double` | Delinquent Tax Amount (upstream field `DelinquentTaxAmount`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Identifying adaptive reuse, historic preservation, and infill redevelopment opportunities in central San Antonio.
- Correlating registered vacant properties with historic districts, TIRZ zones, and code compliance activity.

## Application Limitations & Inappropriate Uses

- Includes only properties registered under OHP's Vacant Building Registration Program, not a complete census of all unoccupied buildings citywide.

## Known Biases, Caveats & Data Preparation

- Mirrored from CoSA's public `OHP_Vacant_Buildings_Parcels_Public` FeatureServer (`services.arcgis.com/g1fRTDLeMgspWrYp`).

## Official References & Provenance

- **Authoritative source page:** [https://www.sa.gov/Directory/Departments/OHP](https://www.sa.gov/Directory/Departments/OHP)
- **Producer:** [CoSA Office of Historic Preservation (OHP)](https://www.sa.gov/Directory/Departments/OHP)
- **License / Terms:** `other` ([City of San Antonio Privacy Policy, GIS Disclaimer, and Terms](https://www.sa.gov/Disclaimer))
