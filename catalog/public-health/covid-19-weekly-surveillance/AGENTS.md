# AGENTS.md — COVID-19 Weekly Surveillance Data

Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) and Bexar County via the CoSA COVID-19 Data Hub.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/collection.json`
- **Upstream source:** `https://cosacovid-cosagis.hub.arcgis.com/datasets/d4ae05fe721c420789604e54abfed6af_0`
- **Key attribute columns:** `objectid`, `globalid`, `CreationDate`, `Creator`, `EditDate`, `Editor`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:4326`
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.

## Quirks & Caveats

- Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations.
- Upstream ArcGIS layer mixes raw `EPSG:3857` Web Mercator meters into `EPSG:4326` coordinates on some rows; ingestion detects and normalizes out-of-range coordinates or drops placeholder `(0, 0)` geometries.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "objectid", "globalid", "CreationDate", "Creator", "EditDate", "Editor"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-health/covid-19-weekly-surveillance/covid-19-weekly-surveillance.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection covid-19-weekly-surveillance
uv run --python 3.13 tools/enrich_all.py --collections covid-19-weekly-surveillance
```
