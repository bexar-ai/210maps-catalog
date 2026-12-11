# TEA Bexar County A–F School Accountability Ratings (SY 2024–2025)

**[Open in data browser](https://210maps.com/#/city-services-permits/tea-bexar-school-ratings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Texas Education Agency (TEA) SY 2024–2025 A–F campus accountability ratings and domain scores for all 520 rated public and open-enrollment charter school campuses physically located in Bexar County across its 15 ISDs and 24 charter districts, joined to verified TEA GIS (November 2026) and AskTED campus locations. Includes overall letter grade (`A`–`F`, `Not Rated`), overall scaled score (0–100), Student Achievement, School Progress, Academic Growth, Relative Performance, Closing the Gaps, enrollment, economically disadvantaged share, and academic distinctions.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/city-services-permits/tea-bexar-school-ratings/tea-bexar-school-ratings.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `campus_number` | `string` | 9-digit Texas Education Agency County-District-Campus Number (CDCN). |
| `campus_name` | `string` | Official public or charter school campus name. |
| `district_number` | `string` | 6-digit TEA County-District Number (CDN). |
| `district_name` | `string` | Independent School District (ISD) or open-enrollment charter district name. |
| `school_type` | `string` | Campus level classification (`Elementary`, `Middle School`, `High School`, `Elem/Secondary`). |
| `grades_served` | `string` | Grade span served at the campus (e.g., `PK - 05`, `09 - 12`). |
| `charter` | `string` | Open-enrollment charter school indicator (`Yes` or `No`). |
| `alternative_education` | `string` | Alternative Education Accountability (AEA) evaluation indicator (`Yes` or `No`). |
| `campus_enrollment_type` | `string` | Campus enrollment / governance classification reported by TEA. |
| `overall_rating` | `string` | TEA SY 2024-2025 overall accountability letter grade (`A`, `B`, `C`, `D`, `F`, or `Not Rated`). |
| `overall_score` | `double` | TEA SY 2024-2025 overall scaled accountability score (0-100; null for Not Rated). |
| `student_achievement_rating` | `string` | Domain 1 (Student Achievement) letter grade. |
| `student_achievement_score` | `double` | Domain 1 (Student Achievement) scaled score (0-100). |
| `school_progress_rating` | `string` | Domain 2 (School Progress) letter grade. |
| `school_progress_score` | `double` | Domain 2 (School Progress) scaled score (0-100). |
| `academic_growth_rating` | `string` | Domain 2A (Academic Growth) letter grade. |
| `academic_growth_score` | `double` | Domain 2A (Academic Growth) scaled score (0-100). |
| `relative_performance_rating` | `string` | Domain 2B (Relative Performance vs economically disadvantaged peers) letter grade. |
| `relative_performance_score` | `double` | Domain 2B (Relative Performance) scaled score (0-100). |
| `closing_the_gaps_rating` | `string` | Domain 3 (Closing the Gaps) letter grade. |
| `closing_the_gaps_score` | `double` | Domain 3 (Closing the Gaps) scaled score (0-100). |
| `number_of_students` | `integer` | Campus student enrollment count reported in TEA SY 2024-2025 accountability. |
| `economically_disadvantaged_pct` | `double` | Percentage of enrolled students identified as economically disadvantaged. |
| `emergent_bilingual_pct` | `double` | Percentage of enrolled students identified as Emergent Bilingual / English Learners. |
| `support_label` | `string` | Federal ESSA school improvement designation (e.g., `CSI`, `TSI`, `ATS`), if any. |
| `distinction_ela_reading` | `string` | Academic Achievement Distinction in ELA/Reading (`Earned` or `Not Earned`). |
| `distinction_mathematics` | `string` | Academic Achievement Distinction in Mathematics. |
| `distinction_science` | `string` | Academic Achievement Distinction in Science. |
| `distinction_soc_studies` | `string` | Academic Achievement Distinction in Social Studies. |
| `distinction_progress` | `string` | Top 25 Percent Comparative Academic Growth Distinction. |
| `distinction_closing_the_gaps` | `string` | Top 25 Percent Comparative Closing the Gaps Distinction. |
| `distinction_postsecondary` | `string` | Postsecondary Readiness Distinction. |
| `address` | `string` | Campus physical street address from TEA GIS / AskTED directory. |
| `website` | `string` | Campus website URL where published by TEA. |
| `geocode_source` | `string` | Origin of the verified campus point coordinates (`TEA GIS Nov 2026` or `TEA AskTED Geocoded Directory`). |
| `school_year` | `string` | Accountability reporting school year (`2024-2025`). |
| `geometry` | `string` | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping TEA A–F school performance and domain scores across all 15 Bexar County ISDs and charter networks.
- Comparing campus-level academic growth (`academic_growth_score`) and economically disadvantaged share (`economically_disadvantaged_pct`) with neighborhood socioeconomic indicators.

## Application Limitations & Inappropriate Uses

- TEA accountability ratings summarize standardized STAAR, CCMR, and graduation metrics for SY 2024–2025 and do not capture full school climate, arts, or extracurricular quality.
- District-level rollup rows from `nui6-x374` (42 districts) and 41 out-of-county satellite campuses operated by Bexar-headquartered charter networks (e.g., Corpus Christi, Brownsville, Del Rio, Killeen) are excluded from this Bexar County campus-point layer; campuses labeled `Not Rated` include early-childhood, alternative, or newly opened campuses.

## Known Biases, Caveats & Data Preparation

- Joined `data.texas.gov` Socrata table `nui6-x374` (`upper(county)='BEXAR'`) on 9-digit `campus_number` (CDCN) against TEA GIS `districts_schools_2026_1105` (486 in-county matches) with fallback coordinates from TEA AskTED (34 matches) for 100% (520/520) coverage of Bexar-located campuses.
- Economically disadvantaged and Emergent Bilingual proportions were converted from 0–1 ratios to 0–100 percentages (`economically_disadvantaged_pct`, `emergent_bilingual_pct`).

## Official References & Provenance

- **Authoritative source page:** [https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374](https://data.texas.gov/dataset/Statewide-Accountability-Ratings-2025/nui6-x374)
- **Producer:** [Texas Education Agency (TEA)](https://tea.texas.gov/)
- **License / Terms:** `other` ([Texas Public Information (TEA Performance Reporting)](https://data.texas.gov/about))
