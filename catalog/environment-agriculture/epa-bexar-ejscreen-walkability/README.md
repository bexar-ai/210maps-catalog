# EPA EJScreen v2.32 Environmental Justice & National Walkability Index (Bexar County Block Groups)

**[Open in data browser](https://210maps.com/#/environment-agriculture/epa-bexar-ejscreen-walkability/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS conventions, attribute notes, join keys, and tested DuckDB queries.

## Overview

All 1,139 Bexar County 2020 Census block groups (`FIPS 48029`) from U.S. EPA EJScreen v2.32 (2024 federal archive via PEDP mirror), enriched with EPA Smart Location Database National Walkability Index scores (1,139 matched block groups), combining 13 pollution/proximity indicators, U.S. percentiles, EJ exceedance counts, and neighborhood walkability.

Preserves the 2024 EPA EJScreen v2.32 release (archived by Public Environmental Data Partners after `ejscreen.epa.gov` went offline) and pairs it with the EPA National Walkability Index so analysts can evaluate air quality, traffic, lead-paint housing, Superfund/UST proximity, and walkability together at Census block-group granularity.

Current row counts, file sizes, checksums, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/epa-bexar-ejscreen-walkability.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT walkability_tier, count(*) AS block_groups,
       sum(ACSTOTPOP) AS total_pop,
       round(avg(P_DEMOGIDX_2), 1) AS avg_ej_pctile,
       round(avg(P_PM25), 1) AS avg_pm25_pctile
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/epa-bexar-ejscreen-walkability/epa-bexar-ejscreen-walkability.parquet')
WHERE walkability_tier IS NOT NULL
GROUP BY walkability_tier
ORDER BY avg_ej_pctile DESC;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `ID` | `string` | 12-digit 2020 Census Block Group GEOID (`48029...`, Bexar County FIPS 48029). |
| `STATE_NAME` | `string` | State name (`Texas`). |
| `ST_ABBREV` | `string` | State postal abbreviation (`TX`). |
| `CNTY_NAME` | `string` | County name (`Bexar County`). |
| `ACSTOTPOP` | `integer` | ACS 2018–2022 total block group population. |
| `ACSTOTHH` | `integer` | ACS total households. |
| `ACSTOTHU` | `integer` | ACS total housing units. |
| `DEMOGIDX_2` | `double` | EPA EJScreen 2-factor Demographic Index (average of low-income % and people-of-color %). |
| `DEMOGIDX_5` | `double` | EPA EJScreen 5-factor Supplemental Demographic Index. |
| `PEOPCOLORPCT` | `double` | Share of block group population identifying as people of color (0–1). |
| `LOWINCPCT` | `double` | Share of population in households below 200% of the federal poverty level (0–1). |
| `UNEMPPCT` | `double` | Unemployment rate share (0–1). |
| `DISABILITYPCT` | `double` | Share of population with a disability (0–1). |
| `LINGISOPCT` | `double` | Share of linguistically isolated households (0–1). |
| `LESSHSPCT` | `double` | Share of adults (25+) with less than high school education (0–1). |
| `UNDER5PCT` | `double` | Share of population under age 5 (0–1). |
| `OVER64PCT` | `double` | Share of population over age 64 (0–1). |
| `LIFEEXPPCT` | `double` | Low life expectancy indicator (1 - life expectancy / max). |
| `PM25` | `double` | Annual average fine particulate matter PM2.5 concentration (µg/m³). |
| `OZONE` | `double` | Summer seasonal average daily maximum 8-hour ozone concentration (ppb). |
| `DSLPM` | `double` | Diesel particulate matter ambient concentration (µg/m³). |
| `RSEI_AIR` | `double` | EPA Risk-Screening Environmental Indicators (RSEI) toxic releases to air score. |
| `PTRAF` | `double` | Traffic proximity and volume (daily vehicle count divided by distance in meters). |
| `PRE1960PCT` | `double` | Share of housing units built before 1960 (lead-based paint indicator, 0–1). |
| `PNPL` | `double` | Superfund National Priorities List (NPL) proximity score (sites per km). |
| `PRMP` | `double` | Risk Management Plan (RMP) chemical facility proximity score (facilities per km). |
| `PTSDF` | `double` | Hazardous waste treatment, storage, and disposal facility (TSDF) proximity score. |
| `UST` | `double` | Underground Storage Tank (UST) and leaking UST density score. |
| `PWDIS` | `double` | Wastewater discharge toxicity-weighted stream concentration indicator. |
| `NO2` | `double` | Annual average nitrogen dioxide (NO₂) concentration (ppb). |
| `DWATER` | `double` | Drinking water non-compliance indicator. |
| `P_DEMOGIDX_2` | `integer` | U.S. national percentile (0–100) for 2-factor Demographic Index. |
| `P_DEMOGIDX_5` | `integer` | U.S. national percentile (0–100) for 5-factor Supplemental Demographic Index. |
| `P_PEOPCOLORPCT` | `integer` | U.S. national percentile (0–100) for people of color share. |
| `P_LOWINCPCT` | `integer` | U.S. national percentile (0–100) for low-income share. |
| `P_UNEMPPCT` | `integer` | U.S. national percentile (0–100) for unemployment rate. |
| `P_DISABILITYPCT` | `integer` | U.S. national percentile (0–100) for disability share. |
| `P_LINGISOPCT` | `integer` | U.S. national percentile (0–100) for limited English speaking households. |
| `P_LESSHSPCT` | `integer` | U.S. national percentile (0–100) for less than high school education. |
| `P_LIFEEXPPCT` | `double` | U.S. national percentile (0–100) for low life expectancy. |
| `P_PM25` | `integer` | U.S. national percentile (0–100) for PM2.5. |
| `P_OZONE` | `integer` | U.S. national percentile (0–100) for Ozone. |
| `P_DSLPM` | `double` | U.S. national percentile (0–100) for Diesel PM. |
| `P_RSEI_AIR` | `integer` | U.S. national percentile (0–100) for Toxic Releases to Air (RSEI). |
| `P_PTRAF` | `double` | U.S. national percentile (0–100) for Traffic Proximity. |
| `P_LDPNT` | `integer` | U.S. national percentile (0–100) for Lead Paint (pre-1960 housing). |
| `P_PNPL` | `double` | U.S. national percentile (0–100) for Superfund Proximity. |
| `P_PRMP` | `double` | U.S. national percentile (0–100) for RMP Facility Proximity. |
| `P_PTSDF` | `double` | U.S. national percentile (0–100) for Hazardous Waste Proximity. |
| `P_UST` | `integer` | U.S. national percentile (0–100) for Underground Storage Tanks. |
| `P_PWDIS` | `double` | U.S. national percentile (0–100) for Wastewater Discharge. |
| `P_NO2` | `integer` | U.S. national percentile (0–100) for NO₂. |
| `P_DWATER` | `double` | U.S. national percentile (0–100) for Drinking Water Non-Compliance. |
| `P_D2_PM25` | `integer` | U.S. national percentile (0–100) for PM2.5 Environmental Justice Index. |
| `P_D2_OZONE` | `integer` | U.S. national percentile (0–100) for Ozone EJ Index. |
| `P_D2_DSLPM` | `double` | U.S. national percentile (0–100) for Diesel PM EJ Index. |
| `P_D2_RSEI_AIR` | `integer` | U.S. national percentile (0–100) for Toxic Air Releases EJ Index. |
| `P_D2_PTRAF` | `double` | U.S. national percentile (0–100) for Traffic Proximity EJ Index. |
| `P_D2_LDPNT` | `integer` | U.S. national percentile (0–100) for Lead Paint EJ Index. |
| `P_D2_PNPL` | `double` | U.S. national percentile (0–100) for Superfund Proximity EJ Index. |
| `P_D2_PRMP` | `double` | U.S. national percentile (0–100) for RMP Proximity EJ Index. |
| `P_D2_PTSDF` | `double` | U.S. national percentile (0–100) for Hazardous Waste Proximity EJ Index. |
| `P_D2_UST` | `integer` | U.S. national percentile (0–100) for Underground Storage Tanks EJ Index. |
| `P_D2_PWDIS` | `double` | U.S. national percentile (0–100) for Wastewater Discharge EJ Index. |
| `P_D2_NO2` | `integer` | U.S. national percentile (0–100) for NO₂ EJ Index. |
| `P_D2_DWATER` | `double` | U.S. national percentile (0–100) for Drinking Water EJ Index. |
| `NPL_CNT` | `integer` | Count of EPA Superfund NPL sites within 5 km buffer. |
| `TSDF_CNT` | `integer` | Count of hazardous waste TSDF sites within 5 km buffer. |
| `EXCEED_COUNT_80` | `integer` | Number of EJ Indexes (out of 13) at or above the 80th U.S. national percentile. |
| `EXCEED_COUNT_90` | `integer` | Number of EJ Indexes (out of 13) at or above the 90th U.S. national percentile. |
| `AREALAND` | `integer` | Block group land area in square meters. |
| `geometry` | `string` | Feature geometry (Polygon) stored in `EPSG:4326` (WGS84). |
| `nat_walk_ind` | `double` | EPA National Walkability Index score (1–20; higher = more walkable) joined from EPA Smart Location Database v3. |
| `walkability_tier` | `string` | Official EPA National Walkability Index tier (`Least Walkable`, `Below Average`, `Above Average`, `Most Walkable`). |
| `walk_d2a_ranked` | `double` | EPA Walkability component rank (1–20): Employment & Household Mix. |
| `walk_d2b_ranked` | `double` | EPA Walkability component rank (1–20): Employment Mix. |
| `walk_d3b_ranked` | `double` | EPA Walkability component rank (1–20): Street Intersection Density. |
| `walk_d4a_ranked` | `double` | EPA Walkability component rank (1–20): Proximity to Transit Stops. |
| `pct_zero_car_hh` | `double` | Share of zero-vehicle households from EPA Smart Location Database. |
| `vmt_per_worker` | `double` | Estimated daily vehicle miles traveled per worker from EPA Smart Location Database. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (`xmin`, `ymin`, `xmax`, `ymax`) enabling DuckDB row-group pruning. |

## Suggested Uses

- Identifying Bexar County neighborhoods facing cumulative environmental burdens (`EXCEED_COUNT_80 >= 6`) across PM2.5, ozone, traffic, and industrial proximity.
- Comparing walkability (`nat_walk_ind`, intersection density, transit proximity) against zero-car households (`pct_zero_car_hh`) and demographic indices.
- Supporting federal/state environmental justice grant applications, climate resilience plans, and urban forestry / heat mitigation targeting.

## Application Limitations & Inappropriate Uses

- EJScreen is a screening-level tool built from modeled national indicators and 5-year ACS estimates (with sampling margins of error at block-group scale) — it is not a site-specific human health risk assessment.
- EPA National Walkability Index (v3) is built on 2010/2018 Census block groups while EJScreen v2.32 uses 2020 Census block groups; block groups that split between 2010 and 2020 were matched via representative-point spatial join.

## Known Biases, Caveats & Data Preparation

- Filtered strictly to Bexar County FIPS `48029` (1,139 block groups); redundant ArcGIS display-bin (`B_*`) and tooltip-text (`T_*`) columns from EJScreen were omitted while preserving all raw indicators, U.S. percentiles (`P_*`), and EJ indexes (`P_D2_*`).
- Joined EPA Walkability Index to 1,139 of 1,139 block groups (by exact `GEOID20`/`GEOID10` match first, then centroid-in-polygon fallback).

## Official References & Provenance

- **Authoritative upstream source:** [PEDP EPA EJScreen v2.32 Block Groups FeatureServer + EPA National Walkability Index MapServer](https://services2.arcgis.com/w4yiQqB14ZaAGzJq/arcgis/rest/services/EJScreen_US_Percentiles_Block_Group_gdb_V_2.32_(Parent)_view/FeatureServer/0)
- **Producer:** [U.S. Environmental Protection Agency (EPA) / Public Environmental Data Partners (PEDP)](https://geodata.epa.gov/arcgis/rest/services/OA/WalkabilityIndex/MapServer/0)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.epa.gov/web-policies-and-procedures/epa-disclaimers))
- [Public Environmental Data Partners — EJScreen v2.32 Zenodo Archive](https://zenodo.org/records/14767363) — Permanent DOI archive of EPA EJScreen v2.32 (DOI 10.5281/zenodo.14767363)
- [EPA National Walkability Index Documentation](https://www.epa.gov/smartgrowth/smart-location-mapping) — Smart Location Database v3 methodology and scoring
