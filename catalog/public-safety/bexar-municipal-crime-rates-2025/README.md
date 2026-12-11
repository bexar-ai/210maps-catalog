# Bexar County Municipal & Unincorporated Crime Rates (2025)

**[Open in data browser](https://210maps.com/#/public-safety/bexar-municipal-crime-rates-2025/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Interactive spatial choropleth joining 2025 Texas DPS 'Crime in Texas' agency-level Index Crime counts, crime rates per 100,000 residents, clearances, clearance percentages, arrests, violent/property offense splits, and Family Violence / Sexual Assault / Hate Crime totals onto all 29 Bexar-area municipal and unincorporated policing polygons: San Antonio (SAPD), all 27 Bexar and Bexar-straddling suburban municipalities (Alamo Heights, Balcones Heights, Castle Hills, China Grove, Cibolo, Converse, Elmendorf, Fair Oaks Ranch, Grey Forest, Helotes, Hill Country Village, Hollywood Park, Kirby, Leon Valley, Live Oak, Lytle, Olmos Park, Sandy Oaks, Schertz, Selma, Shavano Park, Somerset, St. Hedwig, Terrell Hills, Universal City, Von Ormy, Windcrest), and Unincorporated Bexar County (Bexar County Sheriff's Office). Also includes 2025 TCOLE traffic stop totals for every jurisdiction.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/bexar-municipal-crime-rates-2025.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT municipality, agency_name, population, offenses, rate_per_100k, clearance_pct, tcole_2025_stops
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/bexar-municipal-crime-rates-2025/bexar-municipal-crime-rates-2025.parquet')
ORDER BY rate_per_100k DESC NULLS LAST;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `municipality` | `string` | Municipality name (San Antonio, 27 Bexar-area suburban cities/towns, or `Unincorporated Bexar County`). |
| `jurisdiction_type` | `string` | Jurisdiction tier (`Principal City`, `Suburban Municipality`, or `Unincorporated County`). |
| `ori` | `string` | 9-character FBI/DPS Originating Agency Identifier (null for Grey Forest and St. Hedwig which did not report 2025 DPS UCR). |
| `agency_name` | `string` | Primary municipal police department, marshal office, or Bexar County Sheriff's Office serving the polygon. |
| `county` | `string` | Primary Texas DPS reporting county (`Bexar`, `Guadalupe` for Schertz/Cibolo, `Atascosa` for Lytle). |
| `year` | `integer` | Reporting calendar year (`2025`). |
| `population` | `integer` | 2025 Texas DPS agency service population estimate. |
| `offenses` | `integer` | Total 2025 Index Crime offenses reported to Texas DPS. |
| `rate_per_100k` | `double` | 2025 Index Crime rate per 100,000 residents (primary choropleth metric). |
| `clearances` | `integer` | Total 2025 Index Crime offenses cleared by arrest or exceptional means. |
| `clearance_pct` | `double` | 2025 Index Crime clearance percentage (`clearances / offenses * 100`). |
| `arrests` | `integer` | Total 2025 Index Crime arrests reported to Texas DPS. |
| `months_reported` | `integer` | Number of months reported in 2025 (12 for full-year agencies; partial for newly onboarded NIBRS agencies like Sandy Oaks/Von Ormy). |
| `violent_offenses` | `integer` | 2025 violent Index offenses (`murder + rape + robbery + aggravated_assault`). |
| `property_offenses` | `integer` | 2025 property Index offenses (`burglary + larceny + auto_theft`). |
| `murder` | `integer` | 2025 reported murder and non-negligent manslaughter offenses. |
| `rape` | `integer` | 2025 reported rape offenses. |
| `robbery` | `integer` | 2025 reported robbery offenses. |
| `aggravated_assault` | `integer` | 2025 reported aggravated assault offenses. |
| `burglary` | `integer` | 2025 reported burglary offenses. |
| `larceny` | `integer` | 2025 reported larceny-theft offenses. |
| `auto_theft` | `integer` | 2025 reported motor vehicle theft offenses. |
| `arson` | `integer` | 2025 reported arson offenses. |
| `human_trafficking` | `integer` | 2025 reported human trafficking offenses. |
| `family_violence` | `integer` | 2025 family violence incidents from the Texas DPS Family Violence tab. |
| `sexual_assault` | `integer` | 2025 sexual assault incidents from the Texas DPS Sexual Assault tab. |
| `hate_crime` | `integer` | 2025 hate crime incidents from the Texas DPS Hate Crime tab. |
| `tcole_2025_stops` | `integer` | 2025 total motor vehicle traffic stops reported to TCOLE (provides active policing context even for Grey Forest and St. Hedwig). |
| `area_sq_miles` | `double` | Polygon area in square miles computed in Texas South Central State Plane (`EPSG:2278`). |
| `reporting_status` | `string` | Summary of 2025 DPS UCR reporting completeness (`Full 12-Month DPS UCR`, `Partial DPS UCR`, or `TCOLE Only`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Comparing 2025 Index Crime rates (`rate_per_100k`), clearance rates (`clearance_pct`), and total offenses (`offenses`) across San Antonio, every Bexar suburban town, and unincorporated Bexar County on a single interactive map.
- Spatial benchmarking of municipal policing workloads alongside population density, roadway corridors, and commercial retail hubs.

## Application Limitations & Inappropriate Uses

- Crime rates per 100,000 residents are sensitive to small residential populations with large daytime commercial or highway visitor volumes (e.g., Balcones Heights, Live Oak, Selma, Windcrest).
- Grey Forest and St. Hedwig did not submit 2025 DPS UCR crime reports (null crime metrics; retained as polygons with 2025 TCOLE traffic stops for map continuity), and Sandy Oaks (5 months) and Von Ormy (11 months) reflect partial-year 2025 NIBRS onboarding.

## Known Biases, Caveats & Data Preparation

- Municipal polygons combine authoritative CoSA boundaries (`cosa-boundary`), Bexar suburban municipal boundaries (`other-cities-towns`), and `Unincorporated Bexar County` computed as `bexar-county-boundary` minus incorporated city limits.
- Straddling suburban cities (`Schertz`, `Cibolo`, `Lytle`, `Fair Oaks Ranch`, `Selma`, `Elmendorf`) retain their full municipal polygons because Texas DPS reports citywide totals for each police department.

## Official References & Provenance

- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/crime-texas](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **Producer:** [Texas Department of Public Safety / Bexar County GIS / City of San Antonio](https://www.dps.texas.gov/)
- **License / Terms:** `other` ([Texas Public Government Statistical & Municipal GIS Data](https://www.dps.texas.gov/section/crime-records/crime-texas))
