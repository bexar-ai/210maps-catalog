# SmartSA Street Light Sensors — Flood & Water Level

**[Open in data browser](https://210maps.com/#/infrastructure-utilities/smart-streetlights-flood/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

The SmartSA Smart Streetlight program pilots remote lighting controls, and five environmental sensor use-cases on up to 40 streetlights in each of the three Innovation Zones: Downtown, Brooks and the Medical Center for a total of up to 120 streetlights. The goal of the program is to evaluate smart streetlights for their cost effectiveness, feasibility, and benefit to the public.

Published by the City of San Antonio Office of Innovation under the SmartSA pilot program, recording streetlight-mounted flood and water-level sensor telemetry across pilot corridors. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-flood/smart-streetlights-flood.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-flood/smart-streetlights-flood.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/infrastructure-utilities/smart-streetlights-flood/smart-streetlights-flood.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `_id` | `integer` | Publisher field `_id` (`BIGINT`); no separate upstream field definition published. |
| `DateTime` | `string` | Date and Time when the value was read by the sensor in local time |
| `Sensor_id` | `integer` | Sensor unique identifier |
| `Vendor` | `string` | This field is meant to convey the vendor that owns the sensor. |
| `SensorModel` | `string` | This is meant to convey the actual manufacturer model number of the sensor. |
| `Zone` | `string` | Recognized pre-defined zone where sensor is installed. |
| `Temp_C` | `integer` | Publisher field `Temp_C` (`BIGINT`); no separate upstream field definition published. |
| `Temp_F` | `integer` | Publisher field `Temp_F` (`BIGINT`); no separate upstream field definition published. |
| `DistToWL_ft` | `double` | Publisher field `DistToWL_ft` (`DOUBLE`); no separate upstream field definition published. |
| `DistToWL_m` | `double` | Publisher field `DistToWL_m` (`DOUBLE`); no separate upstream field definition published. |
| `DistToDF_ft` | `double` | Publisher field `DistToDF_ft` (`DOUBLE`); no separate upstream field definition published. |
| `DistToDF_m` | `double` | Publisher field `DistToDF_m` (`DOUBLE`); no separate upstream field definition published. |
| `AlertTriggered` | `string` | Y, N value if sensor supports water level alerts and alert was triggered. |
| `SensorStatus` | `string` | Indicates the status of the sensor when the reading was taken. |
| `_source_resource` | `string` | Name of the upstream CKAN resource file from which this row was ingested. |
| `geometry` | `string` | Feature geometry (Point) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Exploratory time-series analysis of urban localized water-level readings across SmartSA pilot streetlight nodes.
- Correlating streetlight sensor episodes with historical weather events, traffic corridors, or neighborhood land use.

## Application Limitations & Inappropriate Uses

- Archived SmartSA pilot sensor deployment (2021); do not use as a live alert feed or as regulatory EPA air-quality, NWS weather, or official FEMA/SARP flood monitoring.

## Known Biases, Caveats & Data Preparation

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/street-light-sensor-data](https://data.sanantonio.gov/dataset/street-light-sensor-data)
- **Producer:** SmartSA
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Open Data SA Portal](https://data.sanantonio.gov/) — Primary CKAN 2.9.11 municipal open data portal
- [CoSA GIS Open Data Hub (ArcGIS Hub)](https://opendata-cosagis.opendata.arcgis.com/) — ITSD GIS Division ArcGIS Hub portal harvested weekly by Open Data SA
- [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/) — Historical SAMHD/GIS COVID-19 ArcGIS Hub harvested by Open Data SA
- [City of San Antonio Records & Data](https://www.sa.gov/Government/Records-Data) — Official sa.gov hub linking Open Data SA, open records, and transparency portals
- [City of San Antonio Privacy Policy & Disclaimer](https://www.sa.gov/Disclaimer) — Official citywide website/data accuracy disclaimer and limitation of liability
- [CoSA Office of Innovation (SmartSA & Civic Tech)](https://www.sa.gov/Directory/Departments/Innovation) — Office of Innovation managing SmartSA and civic data initiatives
