# Edwards Aquifer Monitoring Wells, Springs & Gauges

**[Open in data browser](https://210maps.com/#/environment-agriculture/edwards-aquifer-wells-springs/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Regional network of 198 Edwards Aquifer Authority (EAA) environmental monitoring sites — combining 67 groundwater monitoring wells (including the iconic J-17 San Antonio Pool and J-27 Uvalde Pool index wells), 6 spring sites (including Comal Springs and San Marcos Springs index springs), 85 rain gauges, 26 weather stations, and 14 stream gauges with live EAA Data Portal links.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count active Edwards Aquifer monitoring stations by type in Bexar County
SELECT SiteType, count(*) AS active_stations
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet')
WHERE County = 'Bexar' AND SiteStatus = 'Active'
GROUP BY SiteType
ORDER BY active_stations DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/edwards-aquifer-wells-springs/edwards-aquifer-wells-springs.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `SiteInfoId` | `integer` | EAA database numeric site identifier (NULL for the 2 appended `IndexSprings` records). |
| `Site_Id` | `string` | Station code (e.g., `J17WL`, `J27WL`, `COMALSPR`, `SANMARCOSSPR`, `BEX107RG`). |
| `SiteName` | `string` | Human-readable monitoring station name. |
| `SiteType` | `string` | Station type (`Water Well`, `Index Spring`, `Spring`, `Rain Gauge`, `Weather Station`, `Stream`). |
| `SiteStatus` | `string` | Operational status (`Active` or `Historic`). |
| `County` | `string` | Texas county where the monitoring station is located (12 counties; 51 stations in Bexar County). |
| `Basin` | `string` | Major Texas river basin (`San Antonio`, `Nueces`, `Guadalupe`, `Colorado`). |
| `AquiferZone` | `string` | Edwards Aquifer hydrogeologic zone (`Recharge Zone`, `Artesian Zone`, `Contributing Zone`; NULL on 13 sites outside zoned bounds). |
| `LandElevationFt` | `double` | Ground-surface elevation in feet above sea level (NULL on the 2 appended Index Springs records). |
| `PortalLink` | `string` | Direct HTTPS URL to the station's live telemetry page on `data.edwardsaquifer.org`. |
| `geometry` | `string` | Feature geometry (Point) stored in `EPSG:4326` (WGS84). |
| `IsIndexSite` | `boolean` | Boolean flag (`true` for the 4 official Edwards Aquifer index sites: J-17, J-27, Comal Springs, San Marcos Springs). |
| `SourceLayer` | `string` | Upstream EAA GIS source file (`EAAEnvironmentalDataCollectionSites` or `IndexSprings`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Locating Bexar County and regional Edwards Aquifer groundwater monitoring wells (such as J-17 in San Antonio) and spring discharge stations (Comal and San Marcos Springs) that trigger Stage 1–5 drought restrictions.
- Linking map features directly to live EAA hydrologic time-series charts via the `PortalLink` column.
- Analyzing station density across the Recharge, Contributing, and Artesian zones by county and river basin.

## Application Limitations & Inappropriate Uses

- This dataset provides station locations, metadata, and portal URLs rather than real-time water-level or spring-flow time series; follow `PortalLink` or visit [data.edwardsaquifer.org](https://data.edwardsaquifer.org/) for live J-17 and spring discharge readings.

## Known Biases, Caveats & Data Preparation

- Combines EAA's `EAAEnvironmentalDataCollectionSites` (196 sites, including `J17WL` and `J27WL`) with `IndexSprings` (2 major index springs: `Comal Springs` and `San Marcos Springs`) into one unified `EPSG:4326` layer with `IsIndexSite=true` marking the 4 official drought-index stations (`SourceLayer` tracks exact upstream origin).
- Internal shapefile staff editor username fields (`created_us`, `last_edite`) were dropped; truncated shapefile column names (`AquiferZon`, `LandElevat`) were expanded to `AquiferZone` and `LandElevationFt`.

## Official References & Provenance

- **Authoritative upstream source:** [EAA Environmental Data Collection Sites & Index Springs GIS Downloads](https://www.edwardsaquifer.org/wp-content/uploads/2026/11/EAAEnvironmentalDataCollectionSites.zip)
- **Producer:** [Edwards Aquifer Authority (EAA)](https://www.edwardsaquifer.org/)
- **License:** `other` ([Edwards Aquifer Authority Open GIS Data Disclaimer](https://www.edwardsaquifer.org/aquifer-science/maps-gis/))
- [EAA Real-Time Aquifer Data Portal](https://data.edwardsaquifer.org/) — Live J-17 water levels, springflow, rain gauge, and well telemetry
- [EAA Maps & GIS Downloads](https://www.edwardsaquifer.org/aquifer-science/maps-gis/) — Official shapefile sources for EAA monitoring networks
