# City Services & Permits

**[Open in data browser](https://210maps.com/#/city-services-permits/catalog.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS rules and DuckDB access patterns.

SA311 service requests, address points, Development Services building permits and plan reviews, Board of Adjustment cases, public libraries, schools, and animal shelter intake.

## Collections

| Collection | ID | Format | Rows | Documentation |
| --- | --- | --- | ---: | --- |
| [San Antonio Address Points](https://210maps.com/#/city-services-permits/addresses/collection.json) | `addresses` | GeoParquet + PMTiles | 626,168 | [README](addresses/README.md) · [AGENTS](addresses/AGENTS.md) |
| [Board of Adjustment Cases](https://210maps.com/#/city-services-permits/board-of-adjustments/collection.json) | `board-of-adjustments` | Parquet (Tabular) | 1,191 | [README](board-of-adjustments/README.md) · [AGENTS](board-of-adjustments/AGENTS.md) |
| [Building Permit Applications Submitted](https://210maps.com/#/city-services-permits/building-permit-applications/collection.json) | `building-permit-applications` | GeoParquet + PMTiles | 65,299 | [README](building-permit-applications/README.md) · [AGENTS](building-permit-applications/AGENTS.md) |
| [Building Permits Issued](https://210maps.com/#/city-services-permits/building-permits/collection.json) | `building-permits` | GeoParquet + PMTiles | 528,027 | [README](building-permits/README.md) · [AGENTS](building-permits/AGENTS.md) |
| [Animal Care Services Daily Shelter Intake](https://210maps.com/#/city-services-permits/daily-shelter-intake/collection.json) | `daily-shelter-intake` | Parquet (Tabular) | 1,469 | [README](daily-shelter-intake/README.md) · [AGENTS](daily-shelter-intake/AGENTS.md) |
| [TX HHSC Licensed Childcare Facilities (Bexar County)](https://210maps.com/#/city-services-permits/hhsc-bexar-childcare/collection.json) | `hhsc-bexar-childcare` | GeoParquet + PMTiles | 841 | [README](hhsc-bexar-childcare/README.md) · [AGENTS](hhsc-bexar-childcare/AGENTS.md) |
| [San Antonio Public Libraries](https://210maps.com/#/city-services-permits/libraries/collection.json) | `libraries` | GeoParquet + PMTiles | 30 | [README](libraries/README.md) · [AGENTS](libraries/AGENTS.md) |
| [San Antonio Public Library Branches with Amenities](https://210maps.com/#/city-services-permits/library-branches/collection.json) | `library-branches` | GeoParquet + PMTiles | 31 | [README](library-branches/README.md) · [AGENTS](library-branches/AGENTS.md) |
| [Preliminary Plan Review Meetings](https://210maps.com/#/city-services-permits/preliminary-plan-reviews/collection.json) | `preliminary-plan-reviews` | GeoParquet + PMTiles | 204 | [README](preliminary-plan-reviews/README.md) · [AGENTS](preliminary-plan-reviews/AGENTS.md) |
| [311 Service Calls](https://210maps.com/#/city-services-permits/service-calls-311/collection.json) | `service-calls-311` | GeoParquet + PMTiles | 518,196 | [README](service-calls-311/README.md) · [AGENTS](service-calls-311/AGENTS.md) |
| [TEA Bexar County A–F School Accountability Ratings (SY 2024–2025)](https://210maps.com/#/city-services-permits/tea-bexar-school-ratings/collection.json) | `tea-bexar-school-ratings` | GeoParquet + PMTiles | 520 | [README](tea-bexar-school-ratings/README.md) · [AGENTS](tea-bexar-school-ratings/AGENTS.md) |
| [Texas Education Agency Public & Charter Schools (Bexar County)](https://210maps.com/#/city-services-permits/tea-public-schools/collection.json) | `tea-public-schools` | GeoParquet + PMTiles | 550 | [README](tea-public-schools/README.md) · [AGENTS](tea-public-schools/AGENTS.md) |
| [Tree Variance Requests](https://210maps.com/#/city-services-permits/tree-variance-requests/collection.json) | `tree-variance-requests` | Parquet (Tabular) | 364 | [README](tree-variance-requests/README.md) · [AGENTS](tree-variance-requests/AGENTS.md) |

## License & Provenance

Mirrored from City of San Antonio open data portals (`data.sanantonio.gov` and CoSA GIS ArcGIS Online). See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.
