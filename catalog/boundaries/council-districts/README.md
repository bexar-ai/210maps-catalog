# City Council Districts

**[Open in data browser](https://210maps.com/#/boundaries/council-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This is a graphical polygon dataset depicting the polygon boundaries of the ten City of San Antonio City Council Districts. 2012 Redistricting Plan precleared by D.O.J. under Section 5 of the Voting Rights Act 11/27/2012. Updated per Limited Purpose Annexation Ordinance 2014-11-06-0861, of 36.266 Acres. Ordinance 2014-01-09-0001 of Areas 1 - 4.Updated per Ordinance 2015-01-15-0020, Boundary Adjustment of approx. 1,906.12 Acres (Government Cayon)

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet');
```

### Point-in-Polygon Lookup with GeoParquet Bbox Pruning

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Filter using GeoParquet bbox covering column before exact point-in-polygon lookup (Alamo Plaza)
SELECT District, Name, SqMiles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')
WHERE bbox.xmin <= -98.4861 AND bbox.xmax >= -98.4861
  AND bbox.ymin <= 29.4260 AND bbox.ymax >= 29.4260
  AND ST_Contains(geometry, ST_Point(-98.4861, 29.4260));
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `District` | `integer` | Publisher field `District` (`INTEGER`); no separate upstream field definition published. |
| `Name` | `string` | Publisher field `Name` (`VARCHAR`); no separate upstream field definition published. |
| `SqMiles` | `integer` | Publisher field `SqMiles` (`INTEGER`); no separate upstream field definition published. |
| `GlobalID` | `string` | ArcGIS globally unique feature identifier (UUID). |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (Polygon) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Aggregating municipal service requests, permits, and safety incidents by City Council District or neighborhood association.
- Checking whether a property or project lies inside San Antonio city limits, the Extraterritorial Jurisdiction (ETJ), or an adjacent Bexar County municipality.

## Application Limitations & Inappropriate Uses

- Do not use generalized GIS boundary polygons as legal land surveys or title determinations; consult recorded deeds, plats, or official municipal ordinances for legal boundaries.

## Known Biases, Caveats & Data Preparation

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/513cfef832df4b7489a2df499972401f_2](https://opendata-cosagis.opendata.arcgis.com/datasets/513cfef832df4b7489a2df499972401f_2)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
