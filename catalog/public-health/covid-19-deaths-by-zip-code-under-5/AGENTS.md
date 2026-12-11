# AGENTS.md — COVID-19 Deaths by ZIP Code (Counts Under 5)

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-deaths-by-zip-code-under-5/covid-19-deaths-by-zip-code-under-5.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-deaths-by-zip-code-under-5/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/datasets/3df23beb833b49ea84dbc25ab7b3496f_0`
- **Key attribute columns:** `OBJECTID`, `ZIP_CODE`, `SQMI`, `TotPop2021`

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
SELECT "OBJECTID", "ZIP_CODE", "SQMI", "TotPop2021"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-deaths-by-zip-code-under-5/covid-19-deaths-by-zip-code-under-5.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-deaths-by-zip-code-under-5/covid-19-deaths-by-zip-code-under-5.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-deaths-by-zip-code-under-5
uv run --python 3.13 tools/enrich_all.py --collections covid-19-deaths-by-zip-code-under-5
```
