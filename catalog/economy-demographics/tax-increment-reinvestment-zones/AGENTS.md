# AGENTS.md — Tax Increment Reinvestment Zones (TIRZ)

Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/aaa1340d2e9948e7bc272d5a180e7c83_11`
- **Key attribute columns:** `OBJECTID`, `TIRZNumber`, `TIRZName`, `TIRZStatus`, `Acres`, `YearDesignated`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "TIRZNumber", "TIRZName", "TIRZStatus", "Acres", "YearDesignated"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/tax-increment-reinvestment-zones/tax-increment-reinvestment-zones.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection tax-increment-reinvestment-zones
uv run --python 3.13 tools/enrich_all.py --collections tax-increment-reinvestment-zones
```
