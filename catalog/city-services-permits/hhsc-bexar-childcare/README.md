# TX HHSC Licensed Childcare Facilities (Bexar County)

**[Open in data browser](https://210maps.com/#/city-services-permits/hhsc-bexar-childcare/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Active licensed childcare centers, child-care homes, and residential care operations in Bexar County, Texas from the Texas Health and Human Services Commission (HHSC) Child Care Regulation open dataset (`bc5r-88dy`, CC0 1.0). Includes facility type, licensed capacity, ages served, subsidy acceptance, operating schedules, inspection totals, and weighted deficiency counts.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/hhsc-bexar-childcare/hhsc-bexar-childcare.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `operation_id` | `string` | Unique Texas HHSC Child Care Regulation operation identifier (join key to inspections/citations). |
| `operation_number` | `string` | Public TX HHSC license/permit number. |
| `operation_name` | `string` | Facility name for centers/agencies; anonymized to permit label for residential home-based operations to protect individual privacy. |
| `operation_type` | `string` | HHSC operation category (`Licensed Center`, `Registered Child-Care Home`, `Listed Family Home`, `Licensed Child-Care Home`, `Child Placing Agency`, `General Residential Operation`). |
| `operation_status` | `string` | Current regulatory status (`Y` = active / open). |
| `type_of_issuance` | `string` | Permit issuance type (`Full Permit`, `Initial`, `Registered`, `Listed`). |
| `issuance_date` | `string` | Permit issuance date (`YYYY-MM-DD`). |
| `address_line` | `string` | Street address for commercial centers/agencies (omitted for residential home-based operations for privacy). |
| `city` | `string` | Municipality name. |
| `state` | `string` | State postal abbreviation (`TX`). |
| `zipcode` | `string` | Five-digit ZIP code. |
| `county` | `string` | County name (`BEXAR`). |
| `total_capacity` | `double` | Maximum licensed child capacity. |
| `licensed_to_serve_ages` | `string` | Age groups the facility is authorized to serve. |
| `programs_provided` | `string` | Comma-separated programs and services offered (meals, transportation, drop-in, etc.). |
| `accepts_child_care_subsidies` | `string` | Indicates whether the facility accepts Texas Workforce Commission childcare subsidies (`Y`/`N`). |
| `hours_of_operation` | `string` | Published operating hours. |
| `days_of_operation` | `string` | Published operating days of the week. |
| `conditions_on_permit` | `string` | Indicates whether special regulatory conditions are attached to the permit. |
| `corrective_action` | `string` | Indicates active corrective action plan (`YES`/`NO`). |
| `adverse_action` | `string` | Indicates active adverse regulatory action (`YES`/`NO`). |
| `temporarily_closed` | `string` | Indicates temporary closure status (`Y`/`N`). |
| `total_inspections` | `integer` | Cumulative HHSC inspection count over the current compliance window. |
| `total_assessments` | `integer` | Cumulative HHSC assessment count. |
| `total_reports` | `integer` | Total investigation / incident reports recorded. |
| `deficiency_high` | `integer` | Count of high-risk weighted licensing deficiencies cited. |
| `deficiency_medium_high` | `integer` | Count of medium-high-risk weighted licensing deficiencies cited. |
| `deficiency_medium` | `integer` | Count of medium-risk weighted licensing deficiencies cited. |
| `deficiency_medium_low` | `integer` | Count of medium-low-risk weighted licensing deficiencies cited. |
| `deficiency_low` | `integer` | Count of low-risk weighted licensing deficiencies cited. |
| `website_address` | `string` | Facility website URL for commercial centers (omitted for home-based operations). |
| `geocode_source` | `string` | Origin of point coordinates (US Census Geocoder / TX HHSC / Bexar Address Points for centers; ZIP representative point for residential home operations). |
| `geometry` | `string` | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping childcare desert gaps, licensed seat capacity (`total_capacity`), and subsidy-accepting centers (`accepts_child_care_subsidies`) across Bexar County.
- Joining on `operation_id` with TX HHSC inspection (`m5q4-3y3d`) and non-compliance citation (`tqgd-mf4x`) records for longitudinal compliance research.

## Application Limitations & Inappropriate Uses

- Licensed capacity reflects maximum regulatory seats, not current real-time enrollment openings or infant-slot availability.
- To protect individual privacy, director names, phone numbers, email addresses, and mailing addresses are stripped, and residential home-based operations are anonymized and placed at their ZIP representative point rather than exact home street coordinates.

## Known Biases, Caveats & Data Preparation

- Sourced from `data.texas.gov/resource/bc5r-88dy.json` (`upper(county)='BEXAR'`). Commercial centers and agencies were geocoded via TX HHSC coordinates, US Census Batch Geocoder, and Bexar County Address Points (`geocode_source` documents exact provenance).

## Official References & Provenance

- **Authoritative source page:** [https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy](https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy)
- **Producer:** [Texas Health and Human Services Commission (HHSC)](https://www.hhs.texas.gov/)
- **License / Terms:** `CC0-1.0` ([CC0 1.0 Universal (Public Domain Dedication)](https://creativecommons.org/publicdomain/zero/1.0/))
