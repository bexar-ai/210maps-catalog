# 210maps — San Antonio Open Data

**[Open in data browser](https://210maps.com/) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for DuckDB access patterns, CRS unit conversions (`EPSG:2278` US survey feet vs `EPSG:4326`), and cross-collection join keys.

Cloud-native [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data mirror for the City of San Antonio and Bexar County, Texas. Datasets are republished from [Open Data SA](https://data.sanantonio.gov/), the [CoSA GIS Open Data Hub](https://opendata-cosagis.opendata.arcgis.com/), the [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/), and public county, state, and federal sources into Hilbert-sorted GeoParquet 1.1, PMTiles vector tiles, Cloud-Optimized GeoTIFFs, and ZSTD Parquet tables hosted on [Source Cooperative](https://source.coop/isaaccorley/210maps).

## Thematic Subcatalogs

| Subcatalog | ID | Collections | Scope | Docs |
| --- | --- | --- | --- | --- |
| [Boundaries & Governance](https://210maps.com/#/boundaries/catalog.json) | `boundaries` | 27 (27 spatial, 0 tabular) | Municipal limits, City Council districts, Bexar County boundaries, school districts, annexation history, and neighborhood boundaries for San Antonio, Texas. | [README](boundaries/README.md) |
| [Zoning & Land Use](https://210maps.com/#/zoning-land-use/catalog.json) | `zoning-land-use` | 31 (31 spatial, 0 tabular) | City of San Antonio zoning districts, future land use, SA Tomorrow sub-area plans, historic preservation districts, special overlays, parcels, and subdivision plats. | [README](zoning-land-use/README.md) |
| [Transportation & Mobility](https://210maps.com/#/transportation/catalog.json) | `transportation` | 24 (24 spatial, 0 tabular) | Streets, sidewalks, VIA transit routes and stops, pavement condition, bicycle facilities, traffic counts, bridges, and downtown parking. | [README](transportation/README.md) |
| [Infrastructure, Parks & Sensors](https://210maps.com/#/infrastructure-utilities/catalog.json) | `infrastructure-utilities` | 34 (34 spatial, 0 tabular) | Stormwater drainage networks, Infrastructure Management Program (IMP) projects, municipal bond projects, parks and trails, and SmartSA streetlight sensor data. | [README](infrastructure-utilities/README.md) |
| [Environment, Water & Agriculture](https://210maps.com/#/environment-agriculture/catalog.json) | `environment-agriculture` | 26 (22 vector, 3 raster, 1 tabular) | FEMA floodplains, Edwards Aquifer zones, creeks and watersheds, USDA soils and cropland, ecoregions, TxGIO bare-earth LiDAR elevation, and 60 cm NAIP aerial imagery for Bexar County, Texas. | [README](environment-agriculture/README.md) |
| [Public Safety](https://210maps.com/#/public-safety/catalog.json) | `public-safety` | 35 (18 spatial, 17 tabular) | San Antonio Police Department (SAPD), Bexar County Sheriff (BCSO), and San Antonio Fire Department (SAFD) service records, fire stations, response districts, and public safety facilities. | [README](public-safety/README.md) |
| [City Services & Permits](https://210maps.com/#/city-services-permits/catalog.json) | `city-services-permits` | 13 (10 spatial, 3 tabular) | SA311 service requests, address points, Development Services building permits and plan reviews, Board of Adjustment cases, public libraries, schools, and animal shelter intake. | [README](city-services-permits/README.md) |
| [Economy & Demographics](https://210maps.com/#/economy-demographics/catalog.json) | `economy-demographics` | 29 (10 spatial, 19 tabular) | Census tract equity indicators, Tax Increment Reinvestment Zones (TIRZ), Opportunity Zones, economic development incentives, employment, income, food access, and business metrics. | [README](economy-demographics/README.md) |
| [Public Health](https://210maps.com/#/public-health/catalog.json) | `public-health` | 17 (6 spatial, 11 tabular) | San Antonio Metropolitan Health District and Bexar County COVID-19 surveillance, lab testing, vaccinations, mortality archives, and public health timelines. | [README](public-health/README.md) |

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT District, Name, SqMiles
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet')
ORDER BY District;
```

## License, Provenance & Upstream Quirks

This repository hosts an independent cloud-native mirror of public datasets for San Antonio and Bexar County, Texas, and is not an official City of San Antonio or Bexar County portal. Native Open Data SA CKAN datasets carry [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (`CC-BY-4.0`); CoSA GIS layers are distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer); state and federal collections retain their respective upstream public licenses. Every collection links directly to its authoritative upstream source via `rel: via`.

For verifiable upstream portal bugs, mixed-CRS CSV defects, S3 redirect traps, and SAPD/SAFD coding caveats documented during mirroring, see [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md).
