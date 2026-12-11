# Bexar County Boundary

**[Open in data browser](https://210maps.com/#/boundaries/bexar-county-boundary/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

Bexar.

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-county-boundary/bexar-county-boundary.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-county-boundary/bexar-county-boundary.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-county-boundary/bexar-county-boundary.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `AREA_ID` | `integer` | Publisher field `AREA_ID` (`INTEGER`); no separate upstream field definition published. |
| `NM_AREA_ID` | `integer` | Publisher field `NM_AREA_ID` (`INTEGER`); no separate upstream field definition published. |
| `POLYGON_NM` | `string` | Publisher field `POLYGON_NM` (`VARCHAR`); no separate upstream field definition published. |
| `NM_LANGCD` | `string` | Publisher field `NM_LANGCD` (`VARCHAR`); no separate upstream field definition published. |
| `POLY_NM_TR` | `string` | Publisher field `POLY_NM_TR` (`VARCHAR`); no separate upstream field definition published. |
| `TRANS_TYPE` | `string` | Publisher field `TRANS_TYPE` (`VARCHAR`); no separate upstream field definition published. |
| `FEAT_TYPE` | `string` | Publisher field `FEAT_TYPE` (`VARCHAR`); no separate upstream field definition published. |
| `DETAIL_CTY` | `string` | Publisher field `DETAIL_CTY` (`VARCHAR`); no separate upstream field definition published. |
| `FEAT_COD` | `integer` | Publisher field `FEAT_COD` (`INTEGER`); no separate upstream field definition published. |
| `COVERIND` | `string` | Publisher field `COVERIND` (`VARCHAR`); no separate upstream field definition published. |
| `CLAIMED_BY` | `string` | Publisher field `CLAIMED_BY` (`VARCHAR`); no separate upstream field definition published. |
| `CONTROL_BY` | `string` | Publisher field `CONTROL_BY` (`VARCHAR`); no separate upstream field definition published. |
| `STATE_NM` | `string` | Publisher field `STATE_NM` (`VARCHAR`); no separate upstream field definition published. |
| `AresSqMi` | `double` | Publisher field `AresSqMi` (`DOUBLE`); no separate upstream field definition published. |
| `POP2016` | `integer` | Publisher field `POP2016` (`INTEGER`); no separate upstream field definition published. |
| `POPDensity2016` | `double` | Publisher field `POPDensity2016` (`DOUBLE`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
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

- **Authoritative source page:** [https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Boundary/FeatureServer/0](https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Boundary/FeatureServer/0)
- **Producer:** City of San Antonio GIS / Bexar County
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
