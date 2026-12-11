# San Antonio Address Points

**[Open in data browser](https://210maps.com/#/city-services-permits/addresses/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a graphical point dataset depicting Addresses of San Antonio, Texas.

Maintained by the City of San Antonio ITSD GIS Division and Development Services Department as the authoritative municipal street address point registry. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/addresses/addresses.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/addresses/addresses.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/addresses/addresses.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `AddrKey` | `integer` | Publisher field `AddrKey` (`INTEGER`); no separate upstream field definition published. |
| `HouseNumber` | `integer` | Publisher field `HouseNumber` (`INTEGER`); no separate upstream field definition published. |
| `StreetNameID` | `double` | Publisher field `StreetNameID` (`DOUBLE`); no separate upstream field definition published. |
| `PreDirection` | `string` | Publisher field `PreDirection` (`VARCHAR`); no separate upstream field definition published. |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `AbbrevType` | `string` | Publisher field `AbbrevType` (`VARCHAR`); no separate upstream field definition published. |
| `PostDirection` | `string` | Publisher field `PostDirection` (`VARCHAR`); no separate upstream field definition published. |
| `TownCode` | `string` | Publisher field `TownCode` (`VARCHAR`); no separate upstream field definition published. |
| `CouncilDist` | `string` | Publisher field `CouncilDist` (`VARCHAR`); no separate upstream field definition published. |
| `XCoord` | `double` | Publisher field `XCoord` (`DOUBLE`); no separate upstream field definition published. |
| `YCoord` | `double` | Publisher field `YCoord` (`DOUBLE`); no separate upstream field definition published. |
| `EntryDate` | `integer` | Publisher field `EntryDate` (`BIGINT`); no separate upstream field definition published. |
| `ModifiedDate` | `integer` | Publisher field `ModifiedDate` (`BIGINT`); no separate upstream field definition published. |
| `Address` | `string` | Publisher field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `ExpiredDate` | `integer` | Publisher field `ExpiredDate` (`INTEGER`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Geocoding, address validation, and point-in-polygon assignment of San Antonio addresses to Council Districts, ZIP codes, or zoning districts.

## Application Limitations & Inappropriate Uses

- Address points represent assigned street locations, not legal parcel ownership, occupancy counts, or residential unit totals.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/35fc212b7d944dd0ac7527d6d839729e_15](https://opendata-cosagis.opendata.arcgis.com/datasets/35fc212b7d944dd0ac7527d6d839729e_15)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
