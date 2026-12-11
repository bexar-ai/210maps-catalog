# USDA NRCS SSURGO Soil Survey (Bexar County TX029)

**[Open in data browser](https://210maps.com/#/environment-agriculture/usda-ssurgo-soils/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

Complete countywide USDA Natural Resources Conservation Service (NRCS) Soil Survey Geographic (SSURGO) dataset for Bexar County (`TX029`): 6,090 soil map-unit polygons across 78 soil map units enriched with drainage class, hydrologic soil group (runoff potential), prime farmland classification, shrink-swell dwelling/foundation ratings, flooding frequency, available water storage, bedrock depth, and USDA soil taxonomic order.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Bexar County acreage by Hydrologic Soil Group and dwelling foundation limitation
SELECT hydgrpdcd, engdwobdcd, count(*) AS polygons, ROUND(SUM(poly_acres), 1) AS total_acres
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet')
GROUP BY 1, 2
ORDER BY total_acres DESC;
```

### Spatial Join with San Antonio City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/usda-ssurgo-soils/usda-ssurgo-soils.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `mupolygonkey` | `integer` | Unique USDA SSURGO soil polygon primary key. |
| `areasymbol` | `string` | USDA Soil Survey Area code (`TX029` = Bexar County, Texas). |
| `musym` | `string` | Map unit symbol (78 symbols in Bexar County, e.g., `HsA` = Houston Black clay, `LvB` = Lewisville silty clay). |
| `mukey` | `string` | USDA SSURGO map unit key joining `mupolygon` to `mapunit`, `muaggatt`, and `component`. |
| `muname` | `string` | Full official soil map unit name including soil series, surface texture, and slope range. |
| `mukind` | `string` | Map unit kind (`Consociation`, `Undifferentiated group`, `Complex`, `Association`). |
| `farmlndcl` | `string` | USDA prime farmland classification (`All areas are prime farmland`, `Prime farmland if irrigated`, `Farmland of statewide importance`, `Not prime farmland`, etc.). |
| `muacres` | `integer` | Total countywide acreage of the map unit across Bexar County. |
| `drclassdcd` | `string` | Dominant condition natural soil drainage class (`Well drained`, `Moderately well drained`, `Somewhat excessively drained`). |
| `drclasswettest` | `string` | Wettest component soil drainage class. |
| `hydgrpdcd` | `string` | Hydrologic Soil Group (`A` = low runoff/high infiltration, `B` = moderate, `C` = slow, `D` = high runoff/clayey or shallow bedrock). |
| `hydclprs` | `integer` | Percent of map unit meeting USDA hydric (wetland) soil criteria (`0`, `1`, or `5` in Bexar County). |
| `flodfreqdcd` | `string` | Dominant flooding frequency class (`None`, `Rare`, `Occasional`, `Frequent`). |
| `flodfreqmax` | `string` | Maximum flooding frequency class among map unit components. |
| `pondfreqprs` | `integer` | Percent of map unit subject to surface ponding (`0` or `1`). |
| `slopegraddcp` | `double` | Representative slope gradient (%) of the dominant component. |
| `slopegradwta` | `double` | Weighted-average slope gradient (%) across map unit components. |
| `wtdepannmin` | `double` | Annual minimum water table depth in cm (100% NULL in `TX029` where water table exceeds 200 cm). |
| `wtdepaprjunmin` | `double` | April–June minimum water table depth in cm (100% NULL in `TX029`). |
| `aws025wta` | `double` | Weighted-average available water storage in the top 0–25 cm (cm of water). |
| `aws050wta` | `double` | Weighted-average available water storage in the top 0–50 cm (cm of water). |
| `aws0100wta` | `double` | Weighted-average available water storage in the top 0–100 cm (cm of water). |
| `aws0150wta` | `double` | Weighted-average available water storage in the top 0–150 cm (cm of water). |
| `niccdcd` | `string` | Non-irrigated Land Capability Class (`2`–`8`; lower numbers = higher agricultural suitability). |
| `iccdcd` | `string` | Irrigated Land Capability Class (`1`–`5`; NULL where not rated). |
| `engdwobdcd` | `string` | Engineering rating for dwellings without basements (`Not limited`, `Somewhat limited`, `Very limited`, `Not rated`) — heavily driven by shrink-swell clay and slope. |
| `engdwbdcd` | `string` | Engineering rating for dwellings with basements. |
| `engsldcd` | `string` | Engineering rating for small commercial buildings. |
| `engcmssdcd` | `string` | Engineering suitability for septic tank absorption fields / local roads (`Fair`, `Poor`, `Not rated`). |
| `brockdepmin` | `double` | Minimum depth to bedrock in cm (populated on 23.1% of polygons where bedrock is within 200 cm). |
| `taxorder` | `string` | USDA Soil Taxonomy Order of the dominant component (`Mollisols`, `Alfisols`, `Vertisols`, `Inceptisols`, `Entisols`). |
| `taxclname` | `string` | Full USDA Soil Taxonomy family/subgroup classification of the dominant component. |
| `corcon` | `string` | Risk of corrosion to uncoated concrete (`Low`, `Moderate`, `High`). |
| `corsteel` | `string` | Risk of corrosion to uncoated steel (`Low`, `Moderate`, `High`). |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `poly_acres` | `double` | Individual polygon area in acres computed in `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Screening residential and commercial sites for Bexar County's notorious expansive Blackland Prairie clays (`taxorder='Vertisols'`, `hydgrpdcd='D'`, `engdwobdcd='Very limited'`, e.g., Houston Black clay) that drive foundation movement.
- Mapping prime agricultural soils (`farmlndcl`) and non-irrigated land capability classes (`niccdcd`) across southern and eastern Bexar County.
- Estimating stormwater runoff potential via Hydrologic Soil Groups (`hydgrpdcd` A–D) and soil drainage classes (`drclassdcd`) for hydrology and green-infrastructure siting.

## Application Limitations & Inappropriate Uses

- SSURGO soil lines were mapped at 1:12,000–1:24,000 scale for landscape and planning interpretation; they CANNOT replace a site-specific geotechnical boring and structural engineering report for building foundation design or septic permitting.
- Attributes joined from `muaggatt` and the dominant soil `component` summarize each map unit; complex map units contain minor soil inclusions not broken out spatially.

## Known Biases, Caveats & Data Preparation

- Stored in `EPSG:4326` (WGS84) with `poly_acres` pre-computed in `EPSG:2278`. `wtdepannmin` and `wtdepaprjunmin` are 100% NULL in `TX029` (deep water tables >200 cm in Bexar County); `brockdepmin` is populated only where shallow bedrock occurs within 200 cm (23.1% of polygons, mainly Hill Country limestone).
- Dominant component taxonomy (`taxorder`, `taxclname`) and corrosion ratings (`corcon`, `corsteel`) come from the highest-percentage component (`comppct_r`) of each map unit.

## Official References & Provenance

- **Authoritative upstream source:** [USDA NRCS Soil Data Access (SDA) REST Service (areasymbol='TX029')](https://sdmdataaccess.sc.egov.usda.gov/Tabular/post.rest)
- **Producer:** [USDA Natural Resources Conservation Service (NRCS)](https://websoilsurvey.nrcs.usda.gov/)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 USC 105) / USDA NRCS SSURGO](https://www.nrcs.usda.gov/resources/data-and-reports/soil-survey-geographic-database-ssurgo))
- [USDA NRCS Web Soil Survey](https://websoilsurvey.nrcs.usda.gov/) — Official interactive federal soil map and SSURGO documentation
- [USDA Soil Data Access (SDA)](https://sdmdataaccess.nrcs.usda.gov/) — Authoritative live SQL/REST API for SSURGO data
