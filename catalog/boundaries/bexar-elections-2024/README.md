# Bexar County 2024 Presidential Election Results by Precinct

**[Open in data browser](https://210maps.com/#/boundaries/bexar-elections-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

Official precinct-level November 2024 U.S. Presidential General Election returns across Bexar County published by the Bexar County Elections Department and Bexar County GIS. Each precinct polygon includes Republican, Democratic, Libertarian, and Green vote totals broken down by Early Voting, Election Day, and Absentee ballots, alongside registered voter counts and derived turnout and partisan margin metrics.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet');
```

### Spatial Join with Bexar County ZIP Codes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT z.ZIP, z.PO_NAME, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-elections-2024/bexar-elections-2024.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-zip-codes/bexar-zip-codes.parquet') z
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), ST_Transform(z.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true))
GROUP BY z.ZIP, z.PO_NAME
ORDER BY feature_count DESC
LIMIT 15;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `NAME` | `integer` | Upstream field `NAME` (`BIGINT`); no separate upstream field definition published. |
| `STATESENAT` | `integer` | Texas State Senate District number. |
| `CONG` | `integer` | U.S. Congressional District number. |
| `STATEREP` | `integer` | Texas House of Representatives District number. |
| `Precinct` | `integer` | Official Bexar County voter precinct number. |
| `Rep_Total` | `integer` | Total Republican presidential votes cast in precinct (Early + Election Day + Absentee). |
| `Rep_Percent` | `double` | Republican share of presidential votes cast in precinct (%). |
| `Rep_ElectionDay` | `integer` | Upstream field `Rep_ElectionDay` (`BIGINT`); no separate upstream field definition published. |
| `Rep_Absentee` | `integer` | Upstream field `Rep_Absentee` (`BIGINT`); no separate upstream field definition published. |
| `Rep_EarlyVoting` | `integer` | Upstream field `Rep_EarlyVoting` (`BIGINT`); no separate upstream field definition published. |
| `Dem_Total` | `integer` | Total Democratic presidential votes cast in precinct (Early + Election Day + Absentee). |
| `Dem_Percent` | `double` | Democratic share of presidential votes cast in precinct (%). |
| `Dem_ElectionDay` | `integer` | Upstream field `Dem_ElectionDay` (`BIGINT`); no separate upstream field definition published. |
| `Dem_Absentee` | `integer` | Upstream field `Dem_Absentee` (`BIGINT`); no separate upstream field definition published. |
| `Dem_EarlyVoting` | `integer` | Upstream field `Dem_EarlyVoting` (`BIGINT`); no separate upstream field definition published. |
| `Lib_Total` | `integer` | Upstream field `Lib_Total` (`BIGINT`); no separate upstream field definition published. |
| `Lib_Percent` | `double` | Upstream field `Lib_Percent` (`DOUBLE`); no separate upstream field definition published. |
| `Lib_ElectionDay` | `integer` | Upstream field `Lib_ElectionDay` (`BIGINT`); no separate upstream field definition published. |
| `Lib_Absentee` | `integer` | Upstream field `Lib_Absentee` (`BIGINT`); no separate upstream field definition published. |
| `Lib_EarlyVoting` | `integer` | Upstream field `Lib_EarlyVoting` (`BIGINT`); no separate upstream field definition published. |
| `Green_Total` | `integer` | Upstream field `Green_Total` (`BIGINT`); no separate upstream field definition published. |
| `Green_Percent` | `double` | Upstream field `Green_Percent` (`DOUBLE`); no separate upstream field definition published. |
| `Green_ElectionDay` | `integer` | Upstream field `Green_ElectionDay` (`BIGINT`); no separate upstream field definition published. |
| `Green_Absentee` | `integer` | Upstream field `Green_Absentee` (`BIGINT`); no separate upstream field definition published. |
| `Green_EarlyVoting` | `integer` | Upstream field `Green_EarlyVoting` (`BIGINT`); no separate upstream field definition published. |
| `Total_Registered_Voters` | `integer` | Total registered voters in the precinct for the November 2024 General Election. |
| `Voter_Density` | `integer` | Upstream field `Voter_Density` (`BIGINT`); no separate upstream field definition published. |
| `Area_Acres` | `integer` | Upstream field `Area_Acres` (`BIGINT`); no separate upstream field definition published. |
| `Shape__Area` | `double` | ArcGIS system-computed polygon area in native spatial reference squared units. |
| `Shape__Length` | `double` | ArcGIS system-computed feature length or perimeter in native spatial reference units. |
| `Total_Votes` | `integer` | Derived sum of presidential ballots cast across Republican, Democratic, Libertarian, and Green candidates. |
| `Leading_Party` | `string` | Derived leading party in the 2024 presidential race (`Democratic`, `Republican`, `Tie`, or `No Votes`). |
| `Dem_Margin_Pct` | `double` | Derived Democratic minus Republican vote-share percentage point margin (positive = Democratic lead, negative = Republican lead). |
| `Turnout_Pct` | `double` | Derived presidential ballot turnout percentage (`100 * Total_Votes / Total_Registered_Voters`). |
| `geometry` | `string` | Feature geometry (POLYGON) stored in native CRS `EPSG:2278`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping spatial patterns of voter turnout, Early Voting vs. Election Day ballot shares, and partisan margins across San Antonio and suburban Bexar County precincts.
- Correlating precinct-level election participation with Census demographics, polling-location proximity, and legislative or City Council districts.

## Application Limitations & Inappropriate Uses

- Reflects official precinct aggregates for the November 2024 U.S. Presidential contest only; down-ballot local races and post-2024 precinct boundary revisions are not included.
- Precincts with zero or very few registered voters (such as commercial, military, or uninhabited industrial tracts) can exhibit extreme or null turnout percentages.

## Known Biases, Caveats & Data Preparation

- Native polygons stored in `EPSG:2278` (NAD83 / Texas South Central, US survey feet) from Bexar County's `2024_Presidential_Results/FeatureServer/4`.
- Derived columns (`Total_Votes`, `Leading_Party`, `Dem_Margin_Pct`, `Turnout_Pct`) are computed arithmetically from official candidate totals and `Total_Registered_Voters`.

## Official References & Provenance

- **Authoritative source page:** [https://gis-bexar.opendata.arcgis.com/](https://gis-bexar.opendata.arcgis.com/)
- **Producer:** [Bexar County Elections Department / Bexar County GIS](https://www.bexar.org/1568/Elections-Department)
- **License / Terms:** `other` ([Bexar County GIS Open Data Terms](https://gis-bexar.opendata.arcgis.com/))
