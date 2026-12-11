# Bicycle Facilities Network

**[Open in data browser](https://210maps.com/#/transportation/bike-facilities/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a geographical polyline dataset depicting the locations of projects where Bicycle Paths, Lanes, Routes, or Trails will be installed. This file contains data for the City of San Antonio's Infrastructure Maintenance Program (IMP), which was developed by City Council/staff and adopted by the City Council. All data concerning future projects should be treated as tentative until said years are part of a biannual budget. In order to view the attribute information related to the data points, this data must be joined, based on the PrimaryKey field to a project listing database (dbo.TransportationProjectPortalDataEntry) along with an appropriate definition query (to extract the desired data). The project listing database is maintained by the City of San Antonio Public Works Department's Infrastructure Inventory Management section.

Published by the City of San Antonio Transportation Department and Public Works Department (PWD) supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bike-facilities/bike-facilities.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bike-facilities/bike-facilities.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/bike-facilities/bike-facilities.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `CartID` | `integer` | Publisher field `CartID` (`INTEGER`); no separate upstream field definition published. |
| `BikeFacilityType` | `string` | Coded values (11): `Bike Lane`=Bike Lane, `Buffered Lane`=Buffered Lane, `Cycletrack`=Cycletrack, `Multi Use Path`=Multi Use Path, `Separated Lane`=Separated Lane, `Route`=Route (+5 more in AGENTS.md). |
| `MSAG_Name` | `string` | Publisher field `MSAG_Name` (`VARCHAR`); no separate upstream field definition published. |
| `ProjectName` | `string` | Publisher field `ProjectName` (`VARCHAR`); no separate upstream field definition published. |
| `Jurisdiction` | `string` | Coded values (47): `Alamo Heights`=Alamo Heights, `Balcones Heights`=Balcones Heights, `Bexar County`=Bexar County, `Boerne`=Boerne, `Bulverde`=Bulverde, `Camp Bullis`=Camp Bullis (+41 more in AGENTS.md). |
| `District` | `integer` | Valid numeric range: 0 to 10. |
| `Length` | `integer` | Publisher field `Length` (`INTEGER`); no separate upstream field definition published. |
| `MaintenanceResponsibility` | `string` | Publisher field `MaintenanceResponsibility` (`VARCHAR`); no separate upstream field definition published. |
| `Status` | `string` | Publisher field `Status` (`VARCHAR`); no separate upstream field definition published. |
| `FacilityName` | `string` | Publisher field `FacilityName` (`VARCHAR`); no separate upstream field definition published. |
| `Comments` | `string` | Publisher field `Comments` (`VARCHAR`); no separate upstream field definition published. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LineString) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating sidewalk connectivity, bike facility gaps, pavement condition, traffic control assets, and Vision Zero severe injury corridors.
- Joining street and mobility assets with City Council Districts or equity census tracts for capital prioritization analysis.

## Application Limitations & Inappropriate Uses

- Do not treat GIS street centerlines, low-water crossing markers, or speed hump locations as real-time navigation, routing, or flood-closure alerts.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/55234cc46b954f69a659711b240bdf59_0](https://opendata-cosagis.opendata.arcgis.com/datasets/55234cc46b954f69a659711b240bdf59_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Public Works Department (PWD)](https://www.sa.gov/Directory/Departments/PWD) — Maintains streets, sidewalks, pavements, traffic signs/signals, and stormwater drainage
- [Infrastructure Management Program (IMP)](https://www.sa.gov/Directory/Departments/PWD/Maintenance/IMP) — Rolling multi-year street, sidewalk, alley, and drainage maintenance plan (backs IMP_* GIS layers)
- [PWD Streets & Sidewalks](https://www.sa.gov/Directory/Departments/PWD/Streets-Sidewalks) — Street repair, pothole, cool pavement, and sidewalk programs
- [PWD Storm Water Engineering & Drainage](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater underground pipes, inlets, channels, outfalls, manholes, and flood risk
- [Capital Delivery Department (CDD)](https://www.sa.gov/Directory/Departments/CDD) — Delivers City Bond Program capital projects (backs Bond Project GIS layers)
- [Transportation Department](https://www.sa.gov/Directory/Departments/Transportation) — Multimodal transportation, bike network, Major Thoroughfare Plan, and Vision Zero
