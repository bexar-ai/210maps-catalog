# San Antonio Public Library Branches with Amenities

**[Open in data browser](https://210maps.com/#/city-services-permits/library-branches/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

San Antonio Public Library (SAPL) branch locations (31 branches) from CoSA ArcGIS Online.

Published by the San Antonio Public Library (SAPL) and CoSA GIS documenting public library branches, locations, and branch amenities across Bexar County. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/library-branches/library-branches.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/library-branches/library-branches.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/library-branches/library-branches.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID_1` | `integer` | Secondary ArcGIS internal sequential object identifier. |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `LibraryID` | `integer` | Publisher field `LibraryID` (`INTEGER`); no separate upstream field definition published. |
| `LibraryStatus` | `string` | Publisher field `LibraryStatus` (`VARCHAR`); no separate upstream field definition published. |
| `LibraryName` | `string` | Publisher field `LibraryName` (`VARCHAR`); no separate upstream field definition published. |
| `AliasName` | `string` | Publisher field `AliasName` (`VARCHAR`); no separate upstream field definition published. |
| `Address` | `string` | Publisher field `Address` (`VARCHAR`); no separate upstream field definition published. |
| `ZipCode` | `integer` | Publisher field `ZipCode` (`INTEGER`); no separate upstream field definition published. |
| `Phone` | `string` | Publisher field `Phone` (`VARCHAR`); no separate upstream field definition published. |
| `Fax` | `string` | Publisher field `Fax` (`VARCHAR`); no separate upstream field definition published. |
| `Manager` | `string` | Publisher field `Manager` (`VARCHAR`); no separate upstream field definition published. |
| `ManagerTitle` | `string` | Publisher field `ManagerTitle` (`VARCHAR`); no separate upstream field definition published. |
| `PublicServicesAdmin` | `string` | Publisher field `PublicServicesAdmin` (`VARCHAR`); no separate upstream field definition published. |
| `BranchPhoto` | `string` | Publisher field `BranchPhoto` (`VARCHAR`); no separate upstream field definition published. |
| `BranchDetailLink` | `string` | Publisher field `BranchDetailLink` (`VARCHAR`); no separate upstream field definition published. |
| `FitnessStations` | `integer` | Publisher field `FitnessStations` (`INTEGER`); no separate upstream field definition published. |
| `AssociatedTrails` | `integer` | Publisher field `AssociatedTrails` (`INTEGER`); no separate upstream field definition published. |
| `Playgrounds` | `integer` | Publisher field `Playgrounds` (`INTEGER`); no separate upstream field definition published. |
| `MeetingRooms` | `double` | Publisher field `MeetingRooms` (`DOUBLE`); no separate upstream field definition published. |
| `ManagerPhoto` | `string` | Publisher field `ManagerPhoto` (`VARCHAR`); no separate upstream field definition published. |
| `DrivingDirections` | `string` | Publisher field `DrivingDirections` (`VARCHAR`); no separate upstream field definition published. |
| `VitalRecords` | `integer` | Publisher field `VitalRecords` (`INTEGER`); no separate upstream field definition published. |
| `Lat` | `double` | Publisher field `Lat` (`DOUBLE`); no separate upstream field definition published. |
| `Lon` | `double` | Publisher field `Lon` (`DOUBLE`); no separate upstream field definition published. |
| `LibraryNumIcon` | `string` | Publisher field `LibraryNumIcon` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Measuring neighborhood proximity and transit access to San Antonio Public Library branches and community amenities.

## Application Limitations & Inappropriate Uses

- Verify current operating hours, holiday closures, and branch services directly with San Antonio Public Library before visiting.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/LibraryBranches/FeatureServer/0](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/LibraryBranches/FeatureServer/0)
- **Producer:** San Antonio Public Library / CoSA GIS
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [San Antonio Public Library (SAPL)](https://www.mysapl.org/) — Backs Libraries and LibraryBranches GIS layers
