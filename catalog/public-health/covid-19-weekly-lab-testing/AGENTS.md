# AGENTS.md — COVID-19 Weekly Lab Testing Data

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/datasets/6fd4d7a7d0db4318aa7a747081c6e29a_0`
- **Key attribute columns:** `objectid`, `globalid`, `CreationDate`, `Creator`, `EditDate`, `Editor`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.
- Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; stored as tabular Parquet with Bexar County area-of-interest bbox.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "objectid", "globalid", "CreationDate", "Creator", "EditDate", "Editor"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet')
LIMIT 10;
```

```sql
INSTALL httpfs; LOAD httpfs;

-- Distribution breakdown by Creator
SELECT "Creator", count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-lab-testing/covid-19-weekly-lab-testing.parquet')
GROUP BY 1
ORDER BY record_count DESC
LIMIT 20;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-weekly-lab-testing
uv run --python 3.13 tools/enrich_all.py --collections covid-19-weekly-lab-testing
```
