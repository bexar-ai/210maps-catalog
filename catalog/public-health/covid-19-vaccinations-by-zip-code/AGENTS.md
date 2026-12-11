# AGENTS.md — COVID-19 Vaccinations by ZIP Code

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/datasets/3e9237b58b9b49ddb34b13d39826c509_0`
- **Key attribute columns:** `OBJECTID`, `ZIP_CODE`, `Positive`, `CasesP100000`, `ZipInt`, `ActiveCases`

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
SELECT "OBJECTID", "ZIP_CODE", "Positive", "CasesP100000", "ZipInt", "ActiveCases"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-by-zip-code/covid-19-vaccinations-by-zip-code.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-vaccinations-by-zip-code
uv run --python 3.13 tools/enrich_all.py --collections covid-19-vaccinations-by-zip-code
```
