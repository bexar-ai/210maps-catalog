# AGENTS.md — Good Neighbor Engagement Events

Published by the City of San Antonio Integrated Community Safety Office (ICSO) and public safety agencies covering community engagement events and public safety facilities.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/collection.json`
- **Upstream source:** `https://data.sanantonio.gov/dataset/good-neighbor-engagement-events`
- **Key attribute columns:** `Organization`, `Event`, `Date`, `Attendee_Count`, `Time`, `Council_District`

## CRS & Spatial Conventions

- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.

## Quirks & Caveats

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.


## Runnable Query Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "Organization", "Event", "Date", "Attendee_Count", "Time", "Council_District"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."Council_District" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection good-neighbor-engagement-events
uv run --python 3.13 tools/enrich_all.py --collections good-neighbor-engagement-events
```
