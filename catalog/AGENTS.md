# AGENTS.md — 210maps San Antonio Open Data Catalog

## Overview & Entrypoint

- **STAC Root:** `https://data.source.coop/isaaccorley/210maps/catalog.json`
- **Data Browser:** `https://210maps.com/`
- **Hosting Repository:** `https://source.coop/isaaccorley/210maps`
- **Spec:** Portolan `v0.3.0` / STAC `1.1.0`

Crawl `catalog.json` -> thematic subcatalog `catalog.json` -> leaf `collection.json`. Select assets by `roles` (`data`, `visual`, `style`, `default`, `thumbnail`, `source`), never by asset key.

## Coordinate Reference Systems

- Most City of San Antonio GIS vector layers preserve their native projected CRS: **`EPSG:2278`** (NAD83 / Texas South Central, **US survey feet**) or **`EPSG:6588`** (NAD83(2011) / Texas South Central, **US survey feet**).
- `ST_Area(geometry)` and `ST_Length(geometry)` on `EPSG:2278` / `EPSG:6588` return **square feet** and **feet** (divide by `27,878,400` for square miles or `43,560` for acres; divide length by `5,280` for miles).
- PMTiles archives are always reprojected to Web Mercator / WGS84 for browser rendering.
- Always check a collection's `AGENTS.md` and `DESCRIBE` output before mixing CRS in spatial joins; transform with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when needed.

## Cross-Collection Join Keys

- **City Council Districts (`1`–`10`):** Join `boundaries/council-districts` (`District`) with `public-safety/safd-calls-for-service` (`council_district`), `public-safety/safd-arson-investigations` (`council_district`), `city-services-permits/board-of-adjustments`, and `city-services-permits/service-calls-311`.
- **ZIP Codes (5-digit Texas ZIPs `782xx`):** Join `public-health/covid-19-cases-by-zip-code` or ZIP boundaries with `public-safety/sapd-calls-for-service` (`Postal_Code`), `public-safety/sapd-offenses` (`Zip_Code`), `public-safety/sapd-arrests` (`Zip_Code`), `public-safety/safd-inspections` (`zip_code`), and `economy-demographics/business-by-zip-code` (`ZipCode`).
- **Census Tracts:** Join `economy-demographics/census-tracts-equity-variables` with `economy-demographics/capital-data` and `economy-demographics/access-to-capital`.

## Access Pattern (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Remote bbox-pruned query against Source Cooperative
SELECT *
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')
LIMIT 10;
```

## Notes on Provenance

All data in this catalog is mirrored from City of San Antonio public endpoints (`data.sanantonio.gov` and `services.arcgis.com/g1fRTDLeMgspWrYp`). Check `updated` in each `collection.json` for the latest sync timestamp and follow `rel: via` for the authoritative upstream source.

## Upstream Data Bugs & Quirks

See [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md) for verified upstream City of San Antonio portal bugs (mixed `EPSG:2278`/`EPSG:4326` CSV rows, `EPSG:3857`-in-`CRS84` COVID coordinates, dummy `(0,0)` layers, CKAN S3 `:443` SigV4 redirects, stale sizes, and SAPD/SAFD sentinel codes) and how 210maps normalizes them.
