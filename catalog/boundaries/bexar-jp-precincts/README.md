# Bexar County Justice of the Peace (JP) Precincts & Court Locations

**[Open in data browser](https://210maps.com/#/boundaries/bexar-jp-precincts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Official jurisdictional boundary polygons for Bexar County's four Justice of the Peace (JP) Precincts (`Precinct 1` through `Precinct 4`), enriched with courthouse street addresses, WGS84 coordinates (`court_lon`, `court_lat`), operating and payment/filing window hours, switchboard telephone numbers, and precinct court webpages from `JusticeofthePeace/MapServer/0`. JP courts handle Class C misdemeanors, truancy, small claims, civil debt disputes up to $20,000, and landlord-tenant evictions across Bexar County.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-jp-precincts/bexar-jp-precincts.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Precinct` | `string` | Official Bexar County Justice of the Peace Precinct label (`Precinct 1`–`Precinct 4`). |
| `precinct_number` | `integer` | Numeric Justice of the Peace Precinct identifier (`1`–`4`). |
| `Judge` | `string` | Elected Justice of the Peace presiding over the precinct court as published in Bexar County GIS. |
| `court_location` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: official precinct court bench label (e.g., `Precinct 1 Place 1`). |
| `court_place` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: court place designation. |
| `court_address` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: street address and suite of the Justice of the Peace courthouse. |
| `court_city` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: municipality of the JP courthouse. |
| `court_state` | `string` | Two-letter state code (`TX`). |
| `court_zip` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: 5-digit postal ZIP code of the JP courthouse. |
| `court_telephone` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: public Bexar County JP court switchboard number. |
| `court_hours` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: posted public court hours of operation. |
| `payments_filings_hours` | `string` | Enriched from `JusticeofthePeace/MapServer/0`: posted window hours for court payments and filings. |
| `court_lon` | `double` | Enriched from `JusticeofthePeace/MapServer/0`: WGS84 longitude of the Justice of the Peace courthouse. |
| `court_lat` | `double` | Enriched from `JusticeofthePeace/MapServer/0`: WGS84 latitude of the Justice of the Peace courthouse. |
| `website` | `string` | Official Bexar County Justice of the Peace Precinct court webpage URL. |
| `area_sq_miles` | `double` | Precinct polygon area in square miles computed in native `EPSG:2278`. |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Identifying the proper Justice of the Peace court precinct, courthouse location, and filing hours for any address in Bexar County.
- Cross-referencing JP court jurisdictions with Bexar County Constable Precincts, Commissioner Precincts, and suburban municipal boundaries.

## Application Limitations & Inappropriate Uses

- Elected Judge names and courthouse schedules reflect Bexar County GIS's current published snapshot; verify active docket schedules and Place 1/Place 2 assignments on `bexar.org` before filing.
- Upstream `JusticeofthePeace/MapServer/0` lists one primary Place 1 courthouse per precinct.

## Known Biases, Caveats & Data Preparation

- Mirrored from `maps.bexar.org/arcgis/rest/services/JusticeofthePeace/MapServer/1` (4 precinct polygons) in native `EPSG:2278` and enriched via normalized precinct-number join from `JusticeofthePeace/MapServer/0` (4 courthouse points).
- Upstream `Precinct` strings (`1`–`4`) were standardized to `Precinct 1`–`Precinct 4` alongside numeric `precinct_number` for consistency with `bexar-constable-precincts`.

## Official References & Provenance

- **Authoritative source page:** [https://maps.bexar.org/arcgis/rest/services/JusticeofthePeace/MapServer/1](https://maps.bexar.org/arcgis/rest/services/JusticeofthePeace/MapServer/1)
- **Producer:** [Bexar County GIS / Bexar County Justices of the Peace](https://www.bexar.org/1636/Justices-of-the-Peace)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
