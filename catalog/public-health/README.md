# Public Health

**[Open in data browser](https://210maps.com/#/public-health/catalog.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS rules and DuckDB access patterns.

San Antonio Metropolitan Health District and Bexar County COVID-19 surveillance, lab testing, vaccinations, mortality archives, and public health timelines.

## Collections

| Collection | ID | Format | Rows | Documentation |
| --- | --- | --- | ---: | --- |
| [CDC PLACES Chronic Disease & Health Indicators by Tract (Bexar County, 2025)](https://210maps.com/#/public-health/cdc-places-bexar/collection.json) | `cdc-places-bexar` | GeoParquet + PMTiles | 375 | [README](cdc-places-bexar/README.md) · [AGENTS](cdc-places-bexar/AGENTS.md) |
| [COVID-19 Cases and Deaths by Age Group](https://210maps.com/#/public-health/covid-19-age-groups-tracker/collection.json) | `covid-19-age-groups-tracker` | Parquet (Tabular) | 35 | [README](covid-19-age-groups-tracker/README.md) · [AGENTS](covid-19-age-groups-tracker/AGENTS.md) |
| [Bexar County COVID-19 Cases by ZIP Code](https://210maps.com/#/public-health/covid-19-cases-by-zip-code/collection.json) | `covid-19-cases-by-zip-code` | GeoParquet + PMTiles | 73 | [README](covid-19-cases-by-zip-code/README.md) · [AGENTS](covid-19-cases-by-zip-code/AGENTS.md) |
| [COVID-19 Daily Surveillance Data](https://210maps.com/#/public-health/covid-19-daily-surveillance/collection.json) | `covid-19-daily-surveillance` | Parquet (Tabular) | 1,051 | [README](covid-19-daily-surveillance/README.md) · [AGENTS](covid-19-daily-surveillance/AGENTS.md) |
| [COVID-19 Deaths by ZIP Code](https://210maps.com/#/public-health/covid-19-deaths-by-zip-code/collection.json) | `covid-19-deaths-by-zip-code` | GeoParquet + PMTiles | 66 | [README](covid-19-deaths-by-zip-code/README.md) · [AGENTS](covid-19-deaths-by-zip-code/AGENTS.md) |
| [COVID-19 Deaths by ZIP Code (Counts Under 5)](https://210maps.com/#/public-health/covid-19-deaths-by-zip-code-under-5/collection.json) | `covid-19-deaths-by-zip-code-under-5` | GeoParquet + PMTiles | 12 | [README](covid-19-deaths-by-zip-code-under-5/README.md) · [AGENTS](covid-19-deaths-by-zip-code-under-5/AGENTS.md) |
| [COVID-19 Event Timeline](https://210maps.com/#/public-health/covid-19-event-dates/collection.json) | `covid-19-event-dates` | Parquet (Tabular) | 216 | [README](covid-19-event-dates/README.md) · [AGENTS](covid-19-event-dates/AGENTS.md) |
| [COVID-19 Public Event Timeline](https://210maps.com/#/public-health/covid-19-event-dates-public/collection.json) | `covid-19-event-dates-public` | Parquet (Tabular) | 953 | [README](covid-19-event-dates-public/README.md) · [AGENTS](covid-19-event-dates-public/AGENTS.md) |
| [COVID-19 Cases and Deaths by Race and Ethnicity](https://210maps.com/#/public-health/covid-19-race-ethnicity-tracker/collection.json) | `covid-19-race-ethnicity-tracker` | Parquet (Tabular) | 35 | [README](covid-19-race-ethnicity-tracker/README.md) · [AGENTS](covid-19-race-ethnicity-tracker/AGENTS.md) |
| [COVID-19 Vaccinations by ZIP Code](https://210maps.com/#/public-health/covid-19-vaccinations-by-zip-code/collection.json) | `covid-19-vaccinations-by-zip-code` | GeoParquet + PMTiles | 74 | [README](covid-19-vaccinations-by-zip-code/README.md) · [AGENTS](covid-19-vaccinations-by-zip-code/AGENTS.md) |
| [COVID-19 County Vaccination Statistics](https://210maps.com/#/public-health/covid-19-vaccinations-county-stats/collection.json) | `covid-19-vaccinations-county-stats` | Parquet (Tabular) | 28 | [README](covid-19-vaccinations-county-stats/README.md) · [AGENTS](covid-19-vaccinations-county-stats/AGENTS.md) |
| [COVID-19 County Vaccination Time Series](https://210maps.com/#/public-health/covid-19-vaccinations-county-stats-share/collection.json) | `covid-19-vaccinations-county-stats-share` | Parquet (Tabular) | 2,099 | [README](covid-19-vaccinations-county-stats-share/README.md) · [AGENTS](covid-19-vaccinations-county-stats-share/AGENTS.md) |
| [COVID-19 County Vaccination Summary](https://210maps.com/#/public-health/covid-19-vaccinations-county-summary/collection.json) | `covid-19-vaccinations-county-summary` | Parquet (Tabular) | 26 | [README](covid-19-vaccinations-county-summary/README.md) · [AGENTS](covid-19-vaccinations-county-summary/AGENTS.md) |
| [COVID-19 Weekly Vaccination Totals](https://210maps.com/#/public-health/covid-19-vaccinations-weekly-totals/collection.json) | `covid-19-vaccinations-weekly-totals` | Parquet (Tabular) | 115 | [README](covid-19-vaccinations-weekly-totals/README.md) · [AGENTS](covid-19-vaccinations-weekly-totals/AGENTS.md) |
| [COVID-19 Weekly Summary Data](https://210maps.com/#/public-health/covid-19-weekly-data/collection.json) | `covid-19-weekly-data` | Parquet (Tabular) | 144 | [README](covid-19-weekly-data/README.md) · [AGENTS](covid-19-weekly-data/AGENTS.md) |
| [COVID-19 Weekly Lab Testing Data](https://210maps.com/#/public-health/covid-19-weekly-lab-testing/collection.json) | `covid-19-weekly-lab-testing` | Parquet (Tabular) | 160 | [README](covid-19-weekly-lab-testing/README.md) · [AGENTS](covid-19-weekly-lab-testing/AGENTS.md) |
| [COVID-19 Weekly Surveillance Data](https://210maps.com/#/public-health/covid-19-weekly-surveillance/collection.json) | `covid-19-weekly-surveillance` | GeoParquet + PMTiles | 211 | [README](covid-19-weekly-surveillance/README.md) · [AGENTS](covid-19-weekly-surveillance/AGENTS.md) |

## License & Provenance

Mirrored from City of San Antonio open data portals (`data.sanantonio.gov` and CoSA GIS ArcGIS Online). See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.
