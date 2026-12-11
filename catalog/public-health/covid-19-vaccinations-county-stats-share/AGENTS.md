# AGENTS.md — COVID-19 County Vaccination Time Series

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/maps/6f2b55e8a809403a817025adf84e01d1_0`
- **Key attribute columns:** `Category`, `Category_Description`, `General_Population`, `At_Least_One_Dose`, `Fully_Vaccinated`, `Boosted`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Category", "Category_Description", "General_Population", "At_Least_One_Dose", "Fully_Vaccinated", "Boosted"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Category
SELECT "Category", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats-share/covid-19-vaccinations-county-stats-share.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-vaccinations-county-stats-share
uv run --python 3.13 tools/enrich_all.py --collections covid-19-vaccinations-county-stats-share
```
