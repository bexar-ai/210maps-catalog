# Historic San Antonio Buildings (1896 Sanborn Archive)

**[Open in data browser](https://210maps.com/#/zoning-land-use/historic-san-antonio-1896/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Digitized 1896 historic San Antonio building footprints (`15,349` structures) from the Bexar County GIS historical mapping archive, recording late-19th-century construction materials (`BLDG_TYPE`), land uses (`LANDUSE`), floor counts (`FLOORS`), square footage (`TOTALSQFT`), street addresses, and block numbers.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/historic-san-antonio-1896/historic-san-antonio-1896.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Page` | `string` | Upstream field `Page` (`VARCHAR`); no separate upstream field definition published. |
| `Remarks` | `string` | Upstream field `Remarks` (`VARCHAR`); no separate upstream field definition published. |
| `ColorCode` | `string` | Upstream field `ColorCode` (`VARCHAR`); no separate upstream field definition published. |
| `BLDG_TYPE` | `string` | Upstream field `BLDG_TYPE` (`VARCHAR`); no separate upstream field definition published. |
| `OWNER` | `string` | Upstream field `OWNER` (`VARCHAR`); no separate upstream field definition published. |
| `BAD_SEQ` | `string` | Upstream field `BAD_SEQ` (`VARCHAR`); no separate upstream field definition published. |
| `STREETDIR` | `string` | Upstream field `STREETDIR` (`VARCHAR`); no separate upstream field definition published. |
| `STREETNAME` | `string` | Upstream field `STREETNAME` (`VARCHAR`); no separate upstream field definition published. |
| `STREETTYPE` | `string` | Upstream field `STREETTYPE` (`VARCHAR`); no separate upstream field definition published. |
| `BLOCK` | `integer` | Upstream field `BLOCK` (`BIGINT`); no separate upstream field definition published. |
| `LANDUSE` | `string` | Upstream field `LANDUSE` (`VARCHAR`); no separate upstream field definition published. |
| `FLOORS` | `double` | Upstream field `FLOORS` (`DOUBLE`); no separate upstream field definition published. |
| `TOTALSQFT` | `integer` | Upstream field `TOTALSQFT` (`BIGINT`); no separate upstream field definition published. |
| `OTHER_NUM` | `string` | Upstream field `OTHER_NUM` (`VARCHAR`); no separate upstream field definition published. |
| `BASEMENT` | `string` | Upstream field `BASEMENT` (`VARCHAR`); no separate upstream field definition published. |
| `NUM_ORIG` | `string` | Upstream field `NUM_ORIG` (`VARCHAR`); no separate upstream field definition published. |
| `LETTER` | `string` | Upstream field `LETTER` (`VARCHAR`); no separate upstream field definition published. |
| `VACANT` | `string` | Upstream field `VACANT` (`VARCHAR`); no separate upstream field definition published. |
| `BLDG_KEY` | `string` | Upstream field `BLDG_KEY` (`VARCHAR`); no separate upstream field definition published. |
| `OTHER_BUS` | `string` | Upstream field `OTHER_BUS` (`VARCHAR`); no separate upstream field definition published. |
| `BLDG_OTHER` | `string` | Upstream field `BLDG_OTHER` (`VARCHAR`); no separate upstream field definition published. |
| `WRONG_NUMB` | `string` | Upstream field `WRONG_NUMB` (`VARCHAR`); no separate upstream field definition published. |
| `NO_NUMB` | `string` | Upstream field `NO_NUMB` (`VARCHAR`); no separate upstream field definition published. |
| `NUMB_1911` | `string` | Upstream field `NUMB_1911` (`VARCHAR`); no separate upstream field definition published. |
| `OTHER_ADDR` | `string` | Upstream field `OTHER_ADDR` (`VARCHAR`); no separate upstream field definition published. |
| `RANGE` | `string` | Upstream field `RANGE` (`VARCHAR`); no separate upstream field definition published. |
| `ESTCD97_NU` | `string` | Upstream field `ESTCD97_NU` (`VARCHAR`); no separate upstream field definition published. |
| `ESTCD10_NU` | `string` | Upstream field `ESTCD10_NU` (`VARCHAR`); no separate upstream field definition published. |
| `EST96_NU` | `string` | Upstream field `EST96_NU` (`VARCHAR`); no separate upstream field definition published. |
| `Year` | `string` | Upstream field `Year` (`VARCHAR`); no separate upstream field definition published. |
| `Source` | `string` | Upstream field `Source` (`VARCHAR`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Comparing 1896 urban density, historic commercial corridors, and vernacular construction against modern zoning and historic districts.
- Supporting urban history research, heritage preservation, and before-and-after downtown San Antonio mapping.

## Application Limitations & Inappropriate Uses

- Static historical digitization covering the 1896 urbanized San Antonio footprint only; do not use for modern parcel boundaries or current structure status.

## Known Biases, Caveats & Data Preparation

- Native polygons stored in `EPSG:2278` (NAD83 / Texas South Central, US survey feet); mirrored from Bexar County GIS Open Data Hub.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/datasets/3197173a0dca4e3c8d2578e78d86ff45_0](https://gis-bexar.opendata.arcgis.com/datasets/3197173a0dca4e3c8d2578e78d86ff45_0)
- **Producer:** [Bexar County GIS / Historic San Antonio Digital Mapping](https://gis-bexar.opendata.arcgis.com/)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
