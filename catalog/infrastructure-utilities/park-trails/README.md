# Park Trails

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/park-trails/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

City of San Antonio Parks and Recreation Department/MPO Offroad trail data for bikes and pedestrians.

Published by the City of San Antonio Parks and Recreation Department covering municipal parks, greenway trails, trailheads, and shared-use school park (SPark) sites. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/park-trails/park-trails.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Trail_ID` | `string` | Publisher field `Trail_ID` (`VARCHAR`); no separate upstream field definition published. |
| `TrailType` | `string` | Coded values (5): `Bridge`=Bridge, `Connector`=Connector, `Park Road`=Park Road, `Sidewalk`=Sidewalk, `Trail`=Trail. |
| `TrailSubtype` | `string` | Coded values (9): `Aggregate`=Aggregate, `Asphalt`=Asphalt, `Concrete`=Concrete, `Mulch`=Mulch, `Natural`=Natural, `Pavers`=Pavers (+3 more in AGENTS.md). |
| `TrailName` | `string` | Publisher field `TrailName` (`VARCHAR`); no separate upstream field definition published. |
| `TrailMiles` | `double` | Publisher field `TrailMiles` (`DOUBLE`); no separate upstream field definition published. |
| `TrailSource` | `string` | Coded values (5): `Imagery`=Imagery, `Parks Staff`=Parks Staff, `AsBuilt Planset`=As-Built or Planset, `MPO`=Alamo Area Metropolitan Planning Organization, `COSA ITSD GIS Public Safety`=COSA ITSG GIS Public Safety. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LineString) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Evaluating walkability, trailhead connectivity, and equitable park access by Council District or census tract.
- Mapping Howard W. Peak Greenway Trails, municipal parks, and neighborhood recreation amenities.

## Application Limitations & Inappropriate Uses

- Do not use static GIS park or trail geometries as a live trail-closure, construction-detour, or private property boundary source.

## Known Biases, Caveats & Data Preparation

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).

## Official References & Provenance

- **Authoritative source page:** [https://opendata-cosagis.opendata.arcgis.com/datasets/8fd478b2a1f047dc93b9d50e13a8d412_0](https://opendata-cosagis.opendata.arcgis.com/datasets/8fd478b2a1f047dc93b9d50e13a8d412_0)
- **Producer:** GIS Data
- **License:** `other` ([City of San Antonio Disclaimer](https://www.sa.gov/Disclaimer))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [Parks and Recreation Department](https://www.sa.gov/Directory/Departments/Parks) — Backs Park Boundaries, Park Trails, Park Trailheads, and SPark Sites
