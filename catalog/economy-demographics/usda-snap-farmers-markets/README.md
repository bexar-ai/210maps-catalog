# USDA SNAP-Authorized Retailers & Farmers Markets (Bexar County)

**[Open in data browser](https://210maps.com/#/economy-demographics/usda-snap-farmers-markets/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Unified Bexar County food-access point layer combining active USDA Food and Nutrition Service (FNS) SNAP-authorized retail locations (supermarkets, grocery stores, superstores, convenience stores, specialty food stores) with geocoded Bexar County farmers markets from the USDA Local Food Directory. Source-tagged via `source_dataset` with store types, SNAP/EBT acceptance, and nutrition incentive program details.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/economy-demographics/usda-snap-farmers-markets/usda-snap-farmers-markets.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, ST_Transform(c.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `record_id` | `string` | Prefixed source record identifier (`SNAP-*` for USDA FNS SNAP retailers, `FM-*` for USDA Local Food Farmers Markets). |
| `source_dataset` | `string` | Origin dataset (`USDA SNAP Retailer` or `USDA Farmers Market`). |
| `name` | `string` | Retail store or farmers market name. |
| `store_type` | `string` | USDA retail store classification (e.g., `Convenience Store`, `Supermarket`, `Super Store`, `Small Grocery Store`, `Farmers Market`). |
| `address` | `string` | Physical street address. |
| `city` | `string` | Municipality name. |
| `state` | `string` | Two-letter state abbreviation (`TX`). |
| `zip_code` | `string` | Five-digit ZIP code. |
| `county` | `string` | County name (`BEXAR`). |
| `snap_authorized` | `string` | Whether the location accepts SNAP / EBT (`Yes` or `Not Reported`). |
| `incentive_program` | `string` | Nutrition incentive or federal nutrition assistance programs accepted (e.g., Double Up Food Bucks, WIC FMNP, SFMNP). |
| `grantee_name` | `string` | Incentive program grantee or farmers market sponsoring organization. |
| `accepted_payment` | `string` | Payment methods reported (SNAP/EBT, Credit/Debit, WIC, etc.). |
| `location_site` | `string` | Farmers market site setting (e.g., public park, community center, parking lot). |
| `description` | `integer` | Farmers market description where provided in the USDA Local Food Directory. |
| `geometry` | `string` | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping healthy food retail vs. convenience-store density and farmers market access across Bexar County neighborhoods.
- Overlaying SNAP retail access with USDA low-access tracts, VIA bus stops, and CDC PLACES chronic disease indicators.

## Application Limitations & Inappropriate Uses

- SNAP authorization reflects active FNS retailer registration and does not measure fresh-produce stock, pricing, or hours.
- Farmers market schedules are seasonal; verify current operating days directly with each market organizer.

## Known Biases, Caveats & Data Preparation

- Combines USDA FNS `snap_retailer_location_data/FeatureServer/0` (`State='TX' AND County='BEXAR'`) and USDA Local Food `US_Farmers_Markets/FeatureServer/0` spatially filtered to Bexar County.

## Official References & Provenance

- **Authoritative source page:** [https://www.fns.usda.gov/snap/retailer-locator](https://www.fns.usda.gov/snap/retailer-locator)
- **Producer:** [U.S. Department of Agriculture (USDA FNS / AMS)](https://www.usda.gov/)
- **License / Terms:** `CC0-1.0` ([U.S. Government Public Domain](https://www.usa.gov/government-copyright))
