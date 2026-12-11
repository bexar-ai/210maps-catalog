# AGENTS.md — Community Organizations

Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/boundaries/community-organizations/community-organizations.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/boundaries/community-organizations/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/115356742f23469fb0212126eda17ad3_0`
- **Key attribute columns:** `CommunityOrganization`, `PrimaryContact`, `PrimaryPhoneNumber`, `PrimaryEmailAddress`, `PrimaryAddress`, `AlternateContact`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `DSDNotices`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |

### Decoded Values: `Status`

| Code | Meaning |
| --- | --- |
| `Registered` | Registered |
| `Not Registered` | Not Registered |

### Decoded Values: `AllCoSA`

| Code | Meaning |
| --- | --- |
| `Yes` | Yes |
| `No` | No |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "CommunityOrganization", "PrimaryContact", "PrimaryPhoneNumber", "PrimaryEmailAddress", "PrimaryAddress", "AlternateContact"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/community-organizations/community-organizations.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/community-organizations/community-organizations.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection community-organizations
uv run --python 3.13 tools/enrich_all.py --collections community-organizations
```
