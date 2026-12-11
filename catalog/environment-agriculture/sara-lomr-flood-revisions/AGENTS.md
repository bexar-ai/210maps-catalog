# AGENTS.md — SARA LOMR & LOMC Floodplain Map Revisions (Bexar County)

470 FEMA Letters of Map Revision (LOMR) and Letters of Map Change (LOMC) polygons in Bexar County tracked by the San Antonio River Authority (SARA), spanning effective years 2010–2027 with FEMA case numbers, flooding sources, communities, and official LOMR PDF document identifiers.

## Direct Endpoints

- **GeoParquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/collection.json`
- **Upstream source:** `https://services2.arcgis.com/Eb8y2VjBgkqbQJwk/ArcGIS/rest/services/wse_d2mr_carto_lomr_ro_view/FeatureServer/0`
- **Key attribute columns:** `Case_No`, `Effec_Date`, `effective_year`, `Identifier`, `Fld_Source`, `PDF`, `Community`, `area_acres`

## CRS & Spatial Conventions

- **CRS:** `EPSG:4326` (WGS84 longitude/latitude, X=lon, Y=lat).
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `bbox` covering struct and `ROW_GROUP_SIZE=8192` (`ZSTD`). Filter on `bbox.xmin <= lon AND bbox.xmax >= lon AND bbox.ymin <= lat AND bbox.ymax >= lat` before `ST_Intersects` for minimal HTTP range reads.
- **Area & distance units:** Transform to `EPSG:2278` (NAD83 / Texas South Central, US survey feet) before calling `ST_Area` (divide by `43560.0` for acres or `27878400.0` for sq. miles) or `ST_Length` (divide by `5280.0` for miles).

## Quirks & Caveats

- Spatially filtered to polygons intersecting the official Bexar County boundary.
- Effective dates span 2010–2027; a small fraction of pending or legacy records may have a null `effective_year`.
- Multiple LOMRs can overlap along the same creek reach when successive revisions amend earlier studies.

## Runnable Query Recipes

```sql
-- Recent LOMR flood revisions by effective year
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT Case_No, Effec_Date, Identifier, Fld_Source, Community, PDF
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet')
ORDER BY effective_year DESC NULLS LAST, Case_No
LIMIT 20;
```

```sql
-- Top flooding sources by number of LOMR revisions
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SELECT Fld_Source, count(*) AS revisions, round(sum(area_acres), 1) AS acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/sara-lomr-flood-revisions/sara-lomr-flood-revisions.parquet')
WHERE Fld_Source IS NOT NULL
GROUP BY Fld_Source
ORDER BY revisions DESC
LIMIT 15;
```

