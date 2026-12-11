# AGENTS.md — Sector Plan Land Use

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/sector-plan-land-use/sector-plan-land-use.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/sector-plan-land-use/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/ace3db38018b4a87b415b660c7023f54_10`
- **Key attribute columns:** `OBJECTID`, `PlanName`, `LandUse`, `CenterTiers`, `GlobalID`, `Shape__Area`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `LandUse`

| Code | Meaning |
| --- | --- |
| `Business Park` | Business Park |
| `Commercial` | Commercial |
| `Community Commercial` | Community Commercial |
| `Government Educational` | Government Educational |
| `Heavy Industrial` | Heavy Industrial |
| `High Density Mixed Use` | High Density Mixed Use |
| `High Density Residential` | High Density Residential |
| `Industrial` | Industrial |
| `Institutional` | Institutional |
| `Light Industrial` | Light Industrial |
| `Low Density Mixed Use` | Low Density Mixed Use |
| `Low Density Residential` | Low Density Residential |
| `Low Density Residential Estate` | Low Density Residential Estate |
| `Medium Density Mixed Use` | Medium Density Mixed Use |
| `Medium Density Residential` | Medium Density Residential |
| `Military` | Military |
| `Mixed Use` | Mixed Use |
| `Neighborhood Commercial` | Neighborhood Commercial |
| `Office` | Office |
| `Open Space` | Open Space |
| `Parks` | Parks |
| `Parks Open Space` | Parks Open Space |
| `Parks Recreational` | Parks Recreational |
| `Public Institutional` | Public Institutional |
| `Regional Commercial` | Regional Commercial |
| `Residential` | Residential |
| `Rural Living` | Rural Living |
| `Transit Oriented Development` | Transit Oriented Development |
| `Urban Living` | Urban Living |
| `Urban Low Density Residential` | Urban Low Density Residential |
| `Urban Multi Family Residential` | Urban Multi Family Residential |
| `Urban Single Family Residential` | Urban Single Family Residential |
| `Airport` | Airport |
| `Business Office Park` | Business Office Park |
| `Compact Multi Family Residential` | Compact Multi Family Residential |
| `Agricultural` | Agricultural |
| `Government Institutional
Government Institutional` | Government Institutional |
| `Office Park` | Office Park |
| `Parks GreenSpace` | Parks GreenSpace |
| `Vacant` | Vacant |

### Decoded Values: `CenterTiers`

| Code | Meaning |
| --- | --- |
| `Mixed Use Center` | Mixed Use Center |
| `Regional Center` | Regional Center |
| `Specialized Center` | Specialized Center |
| `Civic Center` | Civic Center |
| `Military Center` | Military Center |
| `Natural Tier` | Natural Tier |
| `Country Tier` | Country Tier |
| `Suburban Tier` | Suburban Tier |
| `General Urban Tier` | General Urban Tier |
| `Urban Core Tier` | Urban Core Tier |
| `Agribusiness Tier` | Agribusiness Tier |
| `Public Institution Tier` | Public Institution Tier |
| `Rural Estate Tier` | Rural Estate Tier |
| `Agribusiness RIMSE Tier` | Agribusiness RIMSE Tier |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "PlanName", "LandUse", "CenterTiers", "GlobalID", "Shape__Area"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/sector-plan-land-use/sector-plan-land-use.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/sector-plan-land-use/sector-plan-land-use.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection sector-plan-land-use
uv run --python 3.13 tools/enrich_all.py --collections sector-plan-land-use
```
