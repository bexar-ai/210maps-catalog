# San Antonio Historic Negro Motorist Green Book Sites (1938–1966)

**[Open in data browser](https://210maps.com/#/boundaries/bexar-green-book-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded archive of 288 historical San Antonio listings from *The Negro Motorist Green Book* (1938–1966) published by Bexar County GIS (`SA_GreenBook_new`). Documents tourist homes, hotels, restaurants, night clubs, barber and beauty shops, service stations, and garages that welcomed Black travelers across San Antonio during the Jim Crow era, heavily concentrated along the historic East Side.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-green-book-sites/bexar-green-book-sites.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-green-book-sites/bexar-green-book-sites.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-green-book-sites/bexar-green-book-sites.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ObjectID` | `integer` | ArcGIS internal sequential object identifier. |
| `Match_addr` | `string` | Modern geocoded street address matched by Bexar County GIS. |
| `Name` | `string` | Historic business, hotel, tourist home, restaurant, or service establishment name listed in The Negro Motorist Green Book. |
| `Address` | `string` | Historic San Antonio street address as printed in the Green Book directory. |
| `Type` | `string` | Establishment category (`Tourist Home`, `Hotel`, `Restaurant`, `Barber Shops`, `Beauty Shop`, `Service Station`, `Garage`, `Night Club`, etc.). |
| `Year` | `integer` | Green Book edition year in which the listing appeared (1938–1966). |
| `City` | `string` | City name (`San Antonio`). |
| `State` | `string` | State name (`Texas`). |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping African American commercial heritage, hospitality corridors, and cultural landmarks in San Antonio across 1938–1966.
- Pairing with `bexar-redlining-1935` and `historic-san-antonio-1896` for historical urban geography and heritage preservation.

## Application Limitations & Inappropriate Uses

- Geocoded to modern San Antonio street addresses; many historic buildings were demolished during mid-20th-century urban renewal and highway construction.
- A single establishment listed across multiple annual Green Book editions appears as one record per edition year.

## Known Biases, Caveats & Data Preparation

- Mirrored from Bexar County GIS (`SA_GreenBook_new/FeatureServer/0`) in native `EPSG:2278`.
- Archival 1938–1966 published directory records only; ArcGIS geocoder diagnostic columns (`Status`, `Score`, `Match_type`, `Addr_type`, negative-epoch `Date`) were trimmed.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County GIS / Bexar County Heritage & Parks](https://gis-bexar.opendata.arcgis.com/)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
