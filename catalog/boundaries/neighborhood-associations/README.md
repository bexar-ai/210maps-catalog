# Neighborhood Associations

**[Open in data browser](https://210maps.com/#/boundaries/neighborhood-associations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This dataset shows all the boundaries for neighborhood and homeowner associations registered with the City of San Antonio.

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/neighborhood-associations/neighborhood-associations.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/neighborhood-associations/neighborhood-associations.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/neighborhood-associations/neighborhood-associations.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `AssociationType` | `string` | Association Type (ArcGIS field `AssociationType`). |
| `PrimaryContact` | `string` | Contact (ArcGIS field `PrimaryContact`). |
| `PrimaryPhoneNumber` | `string` | Phone Number (ArcGIS field `PrimaryPhoneNumber`). |
| `PrimaryEmailAddress` | `string` | Email Address (ArcGIS field `PrimaryEmailAddress`). |
| `PrimaryAddress` | `string` | Address (ArcGIS field `PrimaryAddress`). |
| `AlternateContact` | `string` | Alternate Contact (ArcGIS field `AlternateContact`). |
| `AlternatePhoneNumber` | `string` | Alternate Phone Number (ArcGIS field `AlternatePhoneNumber`). |
| `AlternateEmailAddress` | `string` | Alternate Email Address (ArcGIS field `AlternateEmailAddress`). |
| `AlternateAddress` | `string` | Alternate Address (ArcGIS field `AlternateAddress`). |
| `District` | `string` | Publisher field `District` (`VARCHAR`); no separate upstream field definition published. |
| `MeetingDayAndTime` | `string` | Meeting Day And Time (ArcGIS field `MeetingDayAndTime`). |
| `MeetingLocation` | `string` | Meeting Location (ArcGIS field `MeetingLocation`). |
| `Website` | `string` | Publisher field `Website` (`VARCHAR`); no separate upstream field definition published. |
| `LastUpdated` | `integer` | Last Updated (ArcGIS field `LastUpdated`). |
| `DateFounded` | `double` | Date Founded (ArcGIS field `DateFounded`). |
| `NumberOfMembers` | `double` | Number Of Members (ArcGIS field `NumberOfMembers`). |
| `HousingUnitsInArea` | `double` | Housing Units In Area (ArcGIS field `HousingUnitsInArea`). |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Aggregating municipal service requests, permits, and safety incidents by City Council District or neighborhood association.
- Checking whether a property or project lies inside San Antonio city limits, the Extraterritorial Jurisdiction (ETJ), or an adjacent Bexar County municipality.

## Application Limitations & Inappropriate Uses

- Do not use generalized GIS boundary polygons as legal land surveys or title determinations; consult recorded deeds, plats, or official municipal ordinances for legal boundaries.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/f2b4965f14ab4821a6ebb8bd441b5cea_9](https://opendata-cosagis.opendata.arcgis.com/datasets/f2b4965f14ab4821a6ebb8bd441b5cea_9)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
