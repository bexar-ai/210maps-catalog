# AAMPO Congestion Management Process (CMP) Corridors 2025

**[Open in data browser](https://210maps.com/#/transportation/aampo-congestion-corridors/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

2025 Congestion Management Process (CMP) regional roadway corridor network published by the Alamo Area Metropolitan Planning Organization (AAMPO). Tracks 157 major freeway, expressway, and arterial corridors with performance ratings (`Perf_Level`), composite CMP congestion scores (`CMP_Total_`), volume-to-capacity ratios (`VC_Avg`), average speeds, daily traffic volumes, truck counts, crash totals, and multimodal option indicators.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-congestion-corridors/aampo-congestion-corridors.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-congestion-corridors/aampo-congestion-corridors.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/aampo-congestion-corridors/aampo-congestion-corridors.parquet') d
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
| `CMP_Corrid` | `integer` | CMP Corridor ID (upstream field `CMP_Corrid`). |
| `Shape_Leng` | `double` | Upstream field `Shape_Leng` (`DOUBLE`); no separate upstream field definition published. |
| `CMP_Corr_1` | `integer` | CMP Corridor (upstream field `CMP_Corr_1`). |
| `Street_Nam` | `string` | Street Name (upstream field `Street_Nam`). |
| `LimitTo_1` | `string` | Limit To (upstream field `LimitTo_1`). |
| `LimitFro_1` | `string` | Limit From (upstream field `LimitFro_1`). |
| `ParallelEx` | `string` | Upstream field `ParallelEx` (`VARCHAR`); no separate upstream field definition published. |
| `PE_Score` | `string` | PE Score (upstream field `PE_Score`). |
| `ParallelAr` | `string` | Upstream field `ParallelAr` (`VARCHAR`); no separate upstream field definition published. |
| `PA_Score` | `integer` | PA Score (upstream field `PA_Score`). |
| `DirectCon_` | `string` | DirectCon (upstream field `DirectCon_`). |
| `DC_Score` | `string` | DC Score (upstream field `DC_Score`). |
| `Atl_Roadwa` | `integer` | Alternative Roadway Infrastructure Score (upstream field `Atl_Roadwa`). |
| `VC_Avg` | `double` | VC Avg (upstream field `VC_Avg`). |
| `VC_Score` | `string` | VC Score (upstream field `VC_Score`). |
| `PHED_Flag` | `string` | PHED Flag (upstream field `PHED_Flag`). |
| `PH_Score` | `string` | PH Score (upstream field `PH_Score`). |
| `Truck_Vol_` | `double` | Truck Vol. Avg. (upstream field `Truck_Vol_`). |
| `TV_Score` | `string` | TV Score (upstream field `TV_Score`). |
| `Roadway_Si` | `string` | Roadway Significance (upstream field `Roadway_Si`). |
| `RS_Score` | `string` | RS Score (upstream field `RS_Score`). |
| `System_Dem` | `integer` | System Demand (Recurring) Score (upstream field `System_Dem`). |
| `F2024_Cras` | `string` | 2024 Crash Rate (upstream field `F2024_Cras`). |
| `CR_Score` | `integer` | CR Score (upstream field `CR_Score`). |
| `Shoulders_` | `string` | Shoulders (upstream field `Shoulders_`). |
| `SH_Score` | `integer` | SH Score (upstream field `SH_Score`). |
| `SafeServPa` | `string` | Upstream field `SafeServPa` (`VARCHAR`); no separate upstream field definition published. |
| `SS_Score` | `integer` | SS Score (upstream field `SS_Score`). |
| `IntelTranS` | `string` | ITS Cameras (upstream field `IntelTranS`). |
| `IT_Score` | `integer` | IT Score (upstream field `IT_Score`). |
| `System_D_1` | `integer` | System Demand (Non-Recurring) Score (upstream field `System_D_1`). |
| `PublicTran` | `string` | Upstream field `PublicTran` (`VARCHAR`); no separate upstream field definition published. |
| `PT_Score` | `integer` | PT Score (upstream field `PT_Score`). |
| `Rideshare_` | `string` | Rideshare (upstream field `Rideshare_`). |
| `RS_Score1` | `integer` | RS Score (upstream field `RS_Score1`). |
| `ManagedHOV` | `string` | Upstream field `ManagedHOV` (`VARCHAR`); no separate upstream field definition published. |
| `MH_Score` | `string` | MH Score (upstream field `MH_Score`). |
| `BikePedFac` | `string` | Bicycle Pedestrian Facilities (upstream field `BikePedFac`). |
| `BP_Score` | `integer` | BP Score (upstream field `BP_Score`). |
| `Modal_Opti` | `integer` | Modal Options Score (upstream field `Modal_Opti`). |
| `CMP_Total_` | `integer` | CMP Total Score (upstream field `CMP_Total_`). |
| `Speed_Avg` | `double` | Speed Avg. (upstream field `Speed_Avg`). |
| `Daily_Volu` | `integer` | Daily Volume (upstream field `Daily_Volu`). |
| `F__of_Lane` | `integer` | Number of Lanes (upstream field `F__of_Lane`). |
| `AreaType_2` | `string` | Area Type (upstream field `AreaType_2`). |
| `TruckLnRes` | `string` | Upstream field `TruckLnRes` (`VARCHAR`); no separate upstream field definition published. |
| `Population` | `integer` | Population within 1/4 mile (upstream field `Population`). |
| `Employment` | `integer` | Employment within 1/4 mile (upstream field `Employment`). |
| `ObjectID_1` | `integer` | ArcGIS internal sequential object identifier. |
| `VC_ScoreNu` | `integer` | Upstream field `VC_ScoreNu` (`BIGINT`); no separate upstream field definition published. |
| `VC_Rank` | `string` | VC Rank (upstream field `VC_Rank`). |
| `PH_ScoreNu` | `integer` | Upstream field `PH_ScoreNu` (`BIGINT`); no separate upstream field definition published. |
| `PH_Rank` | `string` | PH Rank (upstream field `PH_Rank`). |
| `TV_ScoreNu` | `integer` | Upstream field `TV_ScoreNu` (`BIGINT`); no separate upstream field definition published. |
| `TV_Rank` | `string` | TV Rank (upstream field `TV_Rank`). |
| `FacilityTp` | `string` | Facility Type (upstream field `FacilityTp`). |
| `AreaType` | `string` | Area Type (upstream field `AreaType`). |
| `Perf_Level` | `string` | Performance Level (upstream field `Perf_Level`). |
| `PageNumber` | `string` | Upstream field `PageNumber` (`VARCHAR`); no separate upstream field definition published. |
| `FreightNet` | `integer` | Freight Network (upstream field `FreightNet`). |
| `Top100Corr` | `integer` | Top 100 Congested Corridor (upstream field `Top100Corr`). |
| `EvacRoutes` | `integer` | Evacuation Routes (upstream field `EvacRoutes`). |
| `Num_Crash` | `integer` | Number of Crashes (upstream field `Num_Crash`). |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `geometry` | `string` | Feature geometry (LINESTRING) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Benchmarking regional corridor congestion severity (`Perf_Level`, `CMP_Total_`, `VC_Avg`) across San Antonio freeways and suburban arterials.
- Evaluating corridor freight relevance (`FreightNet`), evacuation-route designations (`EvacRoutes`), and alignment with funded TIP/MTP capital projects.

## Application Limitations & Inappropriate Uses

- Represents AAMPO's 2025 CMP evaluation baseline rather than live real-time traffic speeds or incident delays.
- Corridor-level averages smooth over localized bottleneck interchanges and peak-hour directional splits.

## Known Biases, Caveats & Data Preparation

- Mirrored from AAMPO's `CMP_Network_2025_hdr/FeatureServer/0` in `EPSG:4326`.

## Official References & Provenance

- **Authoritative source page:** [https://openmap-nexus-aampo.hub.arcgis.com/](https://openmap-nexus-aampo.hub.arcgis.com/)
- **Producer:** [Alamo Area Metropolitan Planning Organization (AAMPO)](https://www.alamoareampo.org/)
- **License / Terms:** `other` ([Alamo Area Metropolitan Planning Organization (AAMPO) Open Data](https://www.alamoareampo.org/))
