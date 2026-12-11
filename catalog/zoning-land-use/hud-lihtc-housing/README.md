# HUD LIHTC Affordable Housing Properties (Bexar County)

**[Open in data browser](https://210maps.com/#/zoning-land-use/hud-lihtc-housing/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded Low-Income Housing Tax Credit (LIHTC) affordable housing developments in Bexar County, Texas from HUD's national LIHTC database. Includes total units, income-restricted low-income units, bedroom mix (0BR–4BR), credit type (4% bond vs. 9% competitive), year placed in service, QCT/DDA status, and funding indicators.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/hud-lihtc-housing/hud-lihtc-housing.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `HUD_ID` | `string` | Unique HUD Low-Income Housing Tax Credit (LIHTC) project identifier. |
| `PROJECT` | `string` | Name of the LIHTC-assisted affordable housing development. |
| `PROJ_ADD` | `string` | Street address of the LIHTC property. |
| `PROJ_CTY` | `string` | City in which the LIHTC property is located. |
| `PROJ_ST` | `string` | Two-letter state abbreviation (`TX`). |
| `PROJ_ZIP` | `string` | Five-digit ZIP code of the property. |
| `STATE_ID` | `string` | Texas Department of Housing and Community Affairs (TDHCA) state project ID. |
| `COMPANY` | `integer` | Sponsor or owner organization name recorded in HUD LIHTC (personal contact fields removed). |
| `ALLOCAMT` | `double` | Annual federal low-income housing tax credit allocation amount in USD. |
| `N_UNITS` | `double` | Total residential housing units in the property. |
| `LI_UNITS` | `double` | Number of rent- and income-restricted low-income tax credit units. |
| `N_0BR` | `double` | Count of efficiency / studio units. |
| `N_1BR` | `double` | Count of 1-bedroom units. |
| `N_2BR` | `double` | Count of 2-bedroom units. |
| `N_3BR` | `double` | Count of 3-bedroom units. |
| `N_4BR` | `double` | Count of 4-or-more-bedroom units. |
| `INC_CEIL` | `string` | Elected income ceiling code (1=50% AMI, 2=60% AMI, 3=Average Income Test). |
| `LOW_CEIL` | `string` | Indicates units set aside below 50% Area Median Income. |
| `YR_PIS` | `double` | Year the property was placed in service (HUD 8888/9999 sentinels normalized to null). |
| `YR_ALLOC` | `double` | Year the tax credit allocation was awarded (sentinels normalized to null). |
| `NON_PROF` | `string` | Non-profit sponsor participation flag (1=Yes, 2=No). |
| `BASIS` | `string` | Indicates Difficult Development Area / Qualified Census Tract 30% basis boost. |
| `BOND` | `string` | Tax-exempt private activity bond financing indicator (1=Yes, 2=No). |
| `HOME` | `string` | HUD HOME Investment Partnerships funding indicator. |
| `CDBG` | `string` | Community Development Block Grant funding indicator. |
| `FHA` | `string` | FHA-insured multifamily mortgage indicator. |
| `RENTASSIST` | `string` | Federal or state project-based rental assistance indicator. |
| `TRGT_POP` | `string` | Indicates whether the development targets a specific resident population. |
| `TRGT_FAM` | `string` | Targets families indicator. |
| `TRGT_ELD` | `string` | Targets elderly / senior residents indicator. |
| `TRGT_DIS` | `string` | Targets residents with disabilities indicator. |
| `TRGT_HML` | `string` | Targets formerly homeless residents indicator. |
| `TYPE` | `string` | HUD LIHTC construction type code (1=New Construction, 2=Acquisition & Rehab, 3=Both, 4=Existing). |
| `CREDIT` | `string` | HUD LIHTC credit percentage code (1=30% PV / 4% Bond, 2=70% PV / 9% Competitive, 3=Both). |
| `DDA` | `string` | Located in a HUD Difficult Development Area indicator. |
| `QCT` | `string` | Located in a HUD Qualified Census Tract indicator. |
| `TRACT2KX` | `string` | 2010/2020 Census tract code. |
| `PLACE_NM2KX` | `string` | Census place / municipality name. |
| `LAT` | `double` | Property latitude (WGS84 decimal degrees). |
| `LON` | `double` | Property longitude (WGS84 decimal degrees). |
| `credit_type_label` | `string` | Human-readable LIHTC credit type decoded from HUD `CREDIT` code. |
| `project_type_label` | `string` | Human-readable construction type decoded from HUD `TYPE` code. |
| `geometry` | `string` | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Analyzing spatial distribution of subsidized affordable housing relative to VIA transit corridors, schools, and opportunity zones.
- Tracking expiring 15-year compliance and 30-year extended-use periods using `YR_PIS` and `LI_UNITS`.

## Application Limitations & Inappropriate Uses

- Covers federal LIHTC developments reported to HUD by TDHCA; does not include market-rate naturally occurring affordable housing (NOAH) or locally funded-only projects.
- Some historical properties may have completed their initial 15-year federal compliance period.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County via HUD filter `STATE2KX='48' AND CURCNTY='29'` (note unpadded `CURCNTY`).
- Personal contact fields (`CONTACT`, `CO_TEL`, `CO_ADD*`) and internal USPS geocoding diagnostic codes were removed prior to publication; HUD sentinel years (`8888`/`9999`) were normalized to null.

## Official References & Provenance

- **Authoritative source page:** [https://www.huduser.gov/portal/datasets/lihtc.html](https://www.huduser.gov/portal/datasets/lihtc.html)
- **Producer:** [U.S. Department of Housing and Urban Development (HUD)](https://www.huduser.gov/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
