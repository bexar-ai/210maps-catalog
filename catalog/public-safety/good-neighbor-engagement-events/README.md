# Good Neighbor Engagement Events

**[Open in data browser](https://210maps.com/#/public-safety/good-neighbor-engagement-events/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.

## Overview

This data set contains community input about top public safety of concerns in their neighborhood. The public has the opportunity to voice their concerns to the City of San Antonio via scheduled events that are focused on to this topic. Learn more about the program fueling the discussions by visiting the Good Neighbor Program website. [https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program.](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program.)

Published by the City of San Antonio Integrated Community Safety Office (ICSO) and public safety agencies covering community engagement events and public safety facilities. Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet')) = 0 -->

## Quick Start

Query the published Parquet directly over HTTP range requests with DuckDB:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet');
```

### Attribute Join with City Council District Boundaries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Join tabular records to City Council District polygons
SELECT c.District, c.Name, count(*) AS record_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/public-safety/good-neighbor-engagement-events/good-neighbor-engagement-events.parquet') t
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON TRY_CAST(regexp_extract(CAST(t."Council_District" AS VARCHAR), '(\d+)', 1) AS INTEGER) = c.District
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `Organization` | `string` | Name of the organization. |
| `Event` | `string` | Name of the event. |
| `Date` | `datetime` | Date of the event. |
| `Attendee_Count` | `integer` | Number of attendees at the event. |
| `Time` | `string` | Time of the event. |
| `Council_District` | `string` | City Council District where the event was held. Citywide events are included where applicable. |
| `Location_Event` | `string` | Location of the event. |
| `Address_Event` | `string` | Address of the event. |
| `Event_ZIP` | `integer` | ZIP Code of the event location. |
| `Dot_Matrix_Image` | `string` | Weblink to an image of the dot matrix activity results. |
| `Sidewalks_FIRST` | `integer` | Number of first-priority votes received for sidewalks. |
| `Sidewalks_SECOND` | `integer` | Number of second-priority votes received for sidewalks. |
| `Dead_Animals_FIRST` | `integer` | Number of first-priority votes received for dead animals. |
| `Dead_Animals_SECOND` | `integer` | Number of second-priority votes received for dead animals. |
| `Loud_Noise_Music_FIRST` | `integer` | Number of first-priority votes received for loud noise or music. |
| `Loud_Noise_Music_SECOND` | `integer` | Number of second-priority votes received for loud noise or music. |
| `Graffiti_FIRST` | `integer` | Number of first-priority votes received for graffiti. |
| `Graffiti_SECOND` | `integer` | Number of second-priority votes received for graffiti. |
| `Lighting_FIRST` | `integer` | Number of first-priority votes received for lighting. |
| `Lighting_SECOND` | `integer` | Number of second-priority votes received for lighting. |
| `Stray_Aggressive_Animals_FIRST` | `integer` | Number of first-priority votes received for stray or aggressive animals. |
| `Stray_Aggressive_Animals_SECOND` | `integer` | Number of second-priority votes received for stray or aggressive animals. |
| `Illegal_Dumping_FIRST` | `integer` | Number of first-priority votes received for illegal dumping. |
| `Illegal_Dumping_SECOND` | `integer` | Number of second-priority votes received for illegal dumping. |
| `Speeding_Unsafe_Roads_FIRST` | `integer` | Number of first-priority votes received for speeding or unsafe roads. |
| `Speeding_Unsafe_Roads_SECOND` | `integer` | Number of second-priority votes received for speeding or unsafe roads. |
| `Overgrown_Trash_Yard_FIRST` | `integer` | Number of first-priority votes received for overgrown or trash yards. |
| `Overgrown_Trash_Yard_SECOND` | `integer` | Number of second-priority votes received for overgrown or trash yards. |
| `Vacant_Property_FIRST` | `integer` | Number of first-priority votes received for vacant property. |
| `Vacant_Property_SECOND` | `integer` | Number of second-priority votes received for vacant property. |
| `Homeless_Encampments_FIRST` | `integer` | Number of first-priority votes received for homeless encampments. |
| `Homeless_Encampments_SECOND` | `integer` | Number of second-priority votes received for homeless encampments. |
| `Suspicious_Persons_FIRST` | `integer` | Number of first-priority votes received for suspicious persons. |
| `Suspicious_Persons_SECOND` | `integer` | Number of second-priority votes received for suspicious persons. |
| `Gun_Fire_Safety_FIRST` | `integer` | Number of first-priority votes received for gunfire and safety. |
| `Gun_Fire_Safety_SECOND` | `integer` | Number of second-priority votes received for gunfire and safety. |
| `Narcotics_FIRST` | `integer` | Number of first-priority votes received for narcotics. |
| `Narcotics_SECOND` | `integer` | Number of second-priority votes received for narcotics. |
| `Illegal_Parking_FIRST` | `integer` | Number of first-priority votes received for illegal parking. |
| `Illegal_Parking_SECOND` | `integer` | Number of second-priority votes received for illegal parking. |

## Suggested Uses

- Mapping community safety outreach events and public safety facilities by City Council District or ZIP code.

## Application Limitations & Inappropriate Uses

- Do not interpret public outreach event logs or static facility layers as live emergency dispatch or active incident status.

## Known Biases, Caveats & Data Preparation

- Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries.

## Official References & Provenance

- **Authoritative source page:** [https://data.sanantonio.gov/dataset/good-neighbor-engagement-events](https://data.sanantonio.gov/dataset/good-neighbor-engagement-events)
- **Producer:** Public  Safety
- **License:** `CC-BY-4.0` ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))
- [Integrated Community Safety Office (ICSO)](https://www.sa.gov/Directory/Departments/ICSO) — Produces the Public Safety Dashboards and Data Preparation PDFs for SAPD & SAFD
- [ICSO Dashboards & Data](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data) — Landing page for Police Response, Fire Response, 311, and Good Neighbor dashboards
- [Public Safety Dashboard: Police Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Police-Response-Dashboard) — Interactive dashboard backed by SAPD Calls for Service, Offenses, and Arrests CSVs
- [Public Safety Dashboard: Fire Response](https://www.sa.gov/Directory/Departments/ICSO/Dashboards-Data/Fire-Response-Dashboard) — Interactive dashboard backed by SAFD Calls for Service, Inspections, and Arson CSVs
- [Good Neighbor Engagement Program (ICSO)](https://www.sa.gov/Directory/Departments/ICSO/Good-Neighbor-Program) — Program page cited directly in Good Neighbor Engagement Events CKAN metadata
- [San Antonio Police Department (SAPD)](https://www.sa.gov/Directory/Departments/SAPD) — Official SAPD homepage
