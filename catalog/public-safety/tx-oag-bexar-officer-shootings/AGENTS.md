# AGENTS.md — Texas OAG Officer-Involved Shootings (Bexar County, 2015–2024)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/tx-oag-bexar-officer-shootings.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/collection.json`
- **Upstream source:** `https://oag.my.site.com/oisreports/apex/OISReportsPage`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Combines Texas OAG statutory filings cleaned by Texas Justice Initiative (`tji-public-cleaned-datasets/shot_civilians.csv` and `shot_officers.csv`), attributing both Texas OAG and Texas Justice Initiative.
- Strictly scrubbed of all PII: removed civilian names, officer names, reporting-officer names/emails, raw street house numbers, and free-text narrative fields.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Annual Bexar County officer-involved shootings by direction and outcome
SELECT incident_year, shoot_type,
       count(*) AS total,
       count(*) FILTER (WHERE injured_or_deceased = 'Deceased') AS fatal
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/tx-oag-bexar-officer-shootings.parquet')
GROUP BY incident_year, shoot_type
ORDER BY incident_year DESC, shoot_type;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Spatial join with San Antonio City Council Districts
SELECT c.District, count(*) AS ois_incidents
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/tx-oag-bexar-officer-shootings/tx-oag-bexar-officer-shootings.parquet') o
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Contains(c.geometry, o.geometry)
GROUP BY c.District
ORDER BY ois_incidents DESC;
```
