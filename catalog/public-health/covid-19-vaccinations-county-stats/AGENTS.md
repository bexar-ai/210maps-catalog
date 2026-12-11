# AGENTS.md — COVID-19 County Vaccination Statistics

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats/covid-19-vaccinations-county-stats.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/maps/c7c96c88ed1d499f8671d94e1fb90e41_0`
- **Key attribute columns:** `CategoryOrder`, `Category`, `Category_Description`, `General_Population`, `At_Least_One_Dose`, `Fully_Vaccinated`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "CategoryOrder", "Category", "Category_Description", "General_Population", "At_Least_One_Dose", "Fully_Vaccinated"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats/covid-19-vaccinations-county-stats.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by CategoryOrder
SELECT "CategoryOrder", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-vaccinations-county-stats/covid-19-vaccinations-county-stats.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-vaccinations-county-stats
uv run --python 3.13 tools/enrich_all.py --collections covid-19-vaccinations-county-stats
```
