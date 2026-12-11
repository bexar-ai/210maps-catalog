# AGENTS.md — Bexar County Municipal & Unincorporated Crime Rates (2025)

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/bexar-municipal-crime-rates-2025.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/collection.json`
- **Upstream source:** `https://www.dps.texas.gov/section/crime-records/crime-texas`

## CRS & Storage Conventions

- **Native CRS:** `EPSG:4326` (WGS84 decimal degrees).
- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (US survey feet) or `EPSG:32614` (UTM Zone 14N meters) before computing areas or distances.
- **Row-group pruning:** Hilbert-sorted GeoParquet 1.1 with `ROW_GROUP_SIZE=8192`, `ZSTD` compression, and `bbox` covering struct (`bbox.xmin`, `bbox.ymin`, `bbox.xmax`, `bbox.ymax`).

## Quirks & Caveats

- Municipal polygons combine authoritative CoSA boundaries (`cosa-boundary`), Bexar suburban municipal boundaries (`other-cities-towns`), and `Unincorporated Bexar County` computed as `bexar-county-boundary` minus incorporated city limits.
- Straddling suburban cities (`Schertz`, `Cibolo`, `Lytle`, `Fair Oaks Ranch`, `Selma`, `Elmendorf`) retain their full municipal polygons because Texas DPS reports citywide totals for each police department.

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Point-in-polygon lookup: which Bexar jurisdiction and 2025 crime rate covers a coordinate?
SELECT municipality, agency_name, population, offenses, rate_per_100k, clearance_pct
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/bexar-municipal-crime-rates-2025.parquet')
WHERE ST_Contains(geometry, ST_Point(-98.468, 29.482));
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Compare San Antonio, Unincorporated Bexar County (BCSO), and suburban municipalities
SELECT jurisdiction_type,
       count(*) AS jurisdictions,
       sum(population) AS total_pop,
       sum(offenses) AS total_offenses,
       round(100000.0 * sum(offenses) / nullif(sum(population), 0), 1) AS weighted_rate_per_100k
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/bexar-municipal-crime-rates-2025.parquet')
WHERE offenses IS NOT NULL
GROUP BY jurisdiction_type
ORDER BY total_offenses DESC;
```
