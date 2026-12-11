# AAMPO Fatal & Serious Injury (KA) Crashes (2019–2024)

**[Open in data browser](https://210maps.com/#/public-safety/aampo-severe-crashes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Geocoded fatal (K) and suspected serious injury (A) motor-vehicle, pedestrian, and bicyclist crashes across the Alamo Area Metropolitan Planning Organization (AAMPO) region from 2019 through 2024, compiled from TxDOT Crash Records Information System (CRIS) finalized releases. Extends road-safety coverage across suburban Bexar municipalities, unincorporated county roads, and neighboring metro counties beyond San Antonio Police Department (SAPD) city limits.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/aampo-severe-crashes/aampo-severe-crashes.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(d.geometry, ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `Crash_ID` | `integer` | Unique TxDOT CRIS crash report identifier. |
| `Date` | `string` | Calendar date of crash (`YYYY-MM-DD`, converted from ArcGIS epoch milliseconds). |
| `Time` | `string` | Upstream field `Time` (`VARCHAR`); no separate upstream field definition published. |
| `Year` | `integer` | Upstream field `Year` (`BIGINT`); no separate upstream field definition published. |
| `Month` | `string` | Upstream field `Month` (`VARCHAR`); no separate upstream field definition published. |
| `Day` | `string` | Upstream field `Day` (`VARCHAR`); no separate upstream field definition published. |
| `Hour` | `string` | Upstream field `Hour` (`VARCHAR`); no separate upstream field definition published. |
| `County` | `string` | Upstream field `County` (`VARCHAR`); no separate upstream field definition published. |
| `City` | `string` | Upstream field `City` (`VARCHAR`); no separate upstream field definition published. |
| `Latitude` | `double` | Upstream field `Latitude` (`DOUBLE`); no separate upstream field definition published. |
| `Longitude` | `double` | Upstream field `Longitude` (`DOUBLE`); no separate upstream field definition published. |
| `Road` | `string` | Upstream field `Road` (`VARCHAR`); no separate upstream field definition published. |
| `Intersecting_Road` | `string` | Intersecting Road (upstream field `Intersecting_Road`). |
| `Intersection_Related` | `string` | Intersection Related (upstream field `Intersection_Related`). |
| `Crash_Severity` | `string` | KABCO maximum injury severity for the crash (`FATAL INJURY` or `SUSPECTED SERIOUS INJURY`). |
| `Manner_of_Collision` | `string` | Manner of Collision (upstream field `Manner_of_Collision`). |
| `Object_Struck` | `string` | Object Struck (upstream field `Object_Struck`). |
| `First_Harmful_Event` | `string` | First Harmful Event (upstream field `First_Harmful_Event`). |
| `Speed_Limit` | `string` | Speed Limit (upstream field `Speed_Limit`). |
| `Lanes` | `integer` | Upstream field `Lanes` (`BIGINT`); no separate upstream field definition published. |
| `Functional_System` | `string` | Functional System (upstream field `Functional_System`). |
| `Road_Class` | `string` | Road Class (upstream field `Road_Class`). |
| `Road_Part` | `string` | Road Part (upstream field `Road_Part`). |
| `Road_Type` | `string` | Road Type (upstream field `Road_Type`). |
| `Rural_Urban_Group` | `string` | Rural Urban Group (upstream field `Rural_Urban_Group`). |
| `Light_Condition` | `string` | Light Condition (upstream field `Light_Condition`). |
| `Weather_Condition` | `string` | Weather Condition (upstream field `Weather_Condition`). |
| `Surface_Condition` | `string` | Surface Condition (upstream field `Surface_Condition`). |
| `At_Intersection_Flag` | `string` | At Intersection Flag (upstream field `At_Intersection_Flag`). |
| `Alcohol_Factor_Flag` | `string` | Alcohol Factor Flag (upstream field `Alcohol_Factor_Flag`). |
| `Drug_Factor_Flag` | `string` | Drug Factor Flag (upstream field `Drug_Factor_Flag`). |
| `CMV_Involved_Flag` | `string` | CMV Involved Flag (upstream field `CMV_Involved_Flag`). |
| `Construction_Zone_Flag` | `string` | Construction Zone Flag (upstream field `Construction_Zone_Flag`). |
| `Active_School_Zone_Flag` | `string` | Active School Zone Flag (upstream field `Active_School_Zone_Flag`). |
| `Speeding_Overlimit_Flag` | `string` | Speeding Overlimit Flag (upstream field `Speeding_Overlimit_Flag`). |
| `On_System_Flag` | `string` | On System Flag (upstream field `On_System_Flag`). |
| `Person_Injury_Severity` | `string` | Contributing Factors List (upstream field `Person_Injury_Severity`). |
| `Total_A` | `integer` | Count of suspected serious injuries (A-severity) in the crash. |
| `Pedalcyclist_A` | `integer` | Upstream field `Pedalcyclist_A` (`BIGINT`); no separate upstream field definition published. |
| `Pedestrian_A` | `integer` | Upstream field `Pedestrian_A` (`BIGINT`); no separate upstream field definition published. |
| `Unrestrained_A` | `integer` | Upstream field `Unrestrained_A` (`BIGINT`); no separate upstream field definition published. |
| `Ejected_A` | `integer` | Upstream field `Ejected_A` (`BIGINT`); no separate upstream field definition published. |
| `Total_K` | `integer` | Count of fatalities (K-severity injuries) in the crash. |
| `Pedalcyclist_K` | `integer` | Upstream field `Pedalcyclist_K` (`BIGINT`); no separate upstream field definition published. |
| `Pedestrian_K` | `integer` | Upstream field `Pedestrian_K` (`BIGINT`); no separate upstream field definition published. |
| `Unrestrained_K` | `integer` | Upstream field `Unrestrained_K` (`BIGINT`); no separate upstream field definition published. |
| `Ejected_K` | `integer` | Upstream field `Ejected_K` (`BIGINT`); no separate upstream field definition published. |
| `Total_KA` | `integer` | Combined fatal and suspected serious injury count (K + A). |
| `AT_User_Type` | `string` | Active transportation user involvement (`Pedestrian`, `Pedalcyclist`, or `N/A`). |
| `DateTime` | `string` | Upstream field `DateTime` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Identifying high-injury corridors, intersections, and vulnerable road-user (pedestrian and cyclist) crash hotspots for Vision Zero and Safe Streets for All (SS4A) planning.
- Comparing suburban and unincorporated severe-crash trends against posted speed limits, lighting, alcohol/speeding flags, and AAMPO Bicycle Level of Traffic Stress (LTS).

## Application Limitations & Inappropriate Uses

- Includes only TxDOT CRIS fatal (K) and suspected serious injury (A) crashes from 2019–2024; minor-injury and property-damage-only crashes are excluded.
- Crash point coordinates reflect TxDOT CRIS geocoded roadway locations and do not imply fault or replace official crash investigation reports.

## Known Biases, Caveats & Data Preparation

- Mirrored from AAMPO's `KA_Crashes_in_AAMPO_Region_from_2019_to_2024` FeatureServer in `EPSG:4326`; epoch millisecond dates converted to ISO `YYYY-MM-DD` strings.
- Covers the full AAMPO multi-county planning region (Bexar, Comal, Guadalupe, Kendall, and portions of adjacent counties); filter `County = 'Bexar'` for county-only totals.

## Official References & Provenance

- **Authoritative source page:** [https://openmap-nexus-aampo.hub.arcgis.com/](https://openmap-nexus-aampo.hub.arcgis.com/)
- **Producer:** [Alamo Area Metropolitan Planning Organization (AAMPO) / TxDOT CRIS](https://www.alamoareampo.org/)
- **License / Terms:** `other` ([Alamo Area Metropolitan Planning Organization (AAMPO) Open Data](https://www.alamoareampo.org/))
