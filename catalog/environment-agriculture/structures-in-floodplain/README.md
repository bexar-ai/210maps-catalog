# Structures in the Floodplain (Bexar County)

**[Open in data browser](https://210maps.com/#/environment-agriculture/structures-in-floodplain/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Point inventory of 9,508 residential, commercial, rural, and public structures mapped inside regulatory floodplains across San Antonio and Bexar County, published by the City of San Antonio GIS / Public Works Storm Water Division with property use class, council district, ZIP code, and jurisdiction.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Floodplain structure exposure by San Antonio City Council District and Category
SELECT Council_District, Category, count(*) AS structures
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet')
GROUP BY 1, 2
ORDER BY Council_District, structures DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/structures-in-floodplain/structures-in-floodplain.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS sequential feature identifier. |
| `PropID` | `string` | Bexar Appraisal District (BCAD) numeric property identifier (as string; null on 7.7% of records). |
| `Situs` | `string` | Street address of the structure or parcel. |
| `State_cd` | `string` | Texas Comptroller / BCAD property state class code (e.g., `A1` Single Family, `F1` Commercial, `E1` Rural Improvements). |
| `State_cd_Description` | `string` | Plain-English description of `State_cd`. |
| `Parcel_Use_Type` | `string` | Grouped parcel land-use category (`Residential`, `Commercial`, `Improved Rural Land`, `Agricultural`, `Vacant`, `Industrial`, `Exempt`, etc.). |
| `Jurisdiction` | `string` | Municipality or `Unincorporated Bexar` where the structure is located (29 jurisdictions). |
| `Council_District` | `string` | San Antonio City Council District (`01`–`10`) or `Outside COSA`. |
| `ZIP` | `string` | 5-digit postal ZIP code. |
| `Category` | `string` | High-level structure exposure bucket (`Residential`, `Commercial`, `Other`). |
| `Notes` | `string` | Publisher annotation (`new` on 735 recently flagged floodplain structures; NULL otherwise). |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Quantifying residential vs. commercial floodplain exposure by San Antonio City Council District, ZIP code, or suburban municipality.
- Prioritizing flood mitigation buyouts, drainage capital projects, and community flood-insurance outreach.
- Cross-referencing exposed structures against FEMA flood zones (`fema-floodplains`) and SARA watershed master plans (`sara-watersheds`).

## Application Limitations & Inappropriate Uses

- Point locations represent structure/parcel centroids mapped against floodplain boundaries for planning and risk screening; they do not establish finished-floor elevation (FFE) or prove that a building sits below Base Flood Elevation.
- Do not use as a substitute for a licensed surveyor's Elevation Certificate or official FEMA Flood Insurance Rate Map determination.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84). To protect residential privacy, the upstream BCAD `Owner` column (individual homeowner names) was stripped during ingestion while preserving public `PropID`, `Situs` address, property state class, use type, jurisdiction, council district, and ZIP code.
- 735 records carry `Notes='new'` indicating structures newly added in recent floodplain updates; 7.73% of rows have null `PropID`.

## Official References & Provenance

- **Authoritative upstream source:** [CoSA ArcGIS Online Structures_In_Floodplain FeatureServer Layer 5](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Structures_In_Floodplain/FeatureServer/5)
- **Producer:** [City of San Antonio Public Works / GIS](https://www.sa.gov/Directory/Departments/PWD/Storm-Water)
- **License:** `other` ([City of San Antonio Privacy Policy, GIS Disclaimer, and Terms](https://www.sa.gov/Disclaimer))
- [CoSA Public Works Storm Water Engineering](https://www.sa.gov/Directory/Departments/PWD/Storm-Water) — Stormwater drainage, floodplain management, and capital projects
- [City of San Antonio GIS Open Data](https://opendata-cosagis.opendata.arcgis.com/) — Municipal GIS portal and disclaimer
