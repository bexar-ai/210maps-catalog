# AGENTS.md — CoSA Zoning Districts

Published by the City of San Antonio Development Services Department (DSD), Planning Department, and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan.

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/collection.json`
- **Upstream source:** `https://opendata-cosagis.opendata.arcgis.com/datasets/5cdc1086f57541e892154eb8e6e86782_12`
- **Key attribute columns:** `OBJECTID`, `ZoneKey`, `CaseNo`, `Base`, `SpecDistrict`, `SpecCondition`

## CRS & Spatial Conventions

- **Native CRS:** `EPSG:2278`
- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.

## Quirks & Caveats

- Stored in native projected CRS `EPSG:2278` (NAD83 / Texas South Central, **US survey feet**). Area and length functions operate in square feet and feet unless transformed.
- Upstream GIS data is distributed "as is" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer).


## Attested Code Tables

### Decoded Values: `Base`

| Code | Meaning |
| --- | --- |
| `C-1` | Commercial District (Sec. 35-310.10b) |
| `C-2` | Commercial District (Sec. 35-310.10c) |
| `C-2NA` | Commercial, Nonalcoholic Sales District (Sec. 35-310.10e) |
| `C-2P` | Commercial Pedestrian |
| `C-2PNA` | Commercial Pedestrian Nonalcoholic Sales |
| `C-3` | Commercial District (Sec. 35-310.10d) |
| `C-3NA` | Commercial District, Nonalcoholic Sales (Sec. 35-310.10e) |
| `C-3R` | Commercial District, Restrictive Alcoholic Sales (Sec 35-310.10e) |
| `D` | Downtown District (Sec. 35-310.11) |
| `DR` | Development Reserve (Sec. 35-352) |
| `FR` | Farm and Ranch |
| `I-1` | General Industrial District (Sec. 35-310.13) |
| `I-2` | Heavy Industrial District (Sec. 35-310.14) |
| `L` | Light Industrial District (Sec. 35-310.12) |
| `MF-18` | Limited Density Multi-Family District |
| `MF-25` | Multi-Family District (Sec. 35-310.07) |
| `MF-33` | Multi-Family District (Sec. 35-310.07) |
| `MF-40` | Multi-Family District (Sec. 35-310.07) |
| `MF-50` | Multi-Family District (Sec. 35-310.07) |
| `MF-65` | Multi-Family District (Sec. 35-310.07) |
| `MH` | Manufactured Housing District (Sec. 35-354) |
| `MI-1` | Mixed Light Industry |
| `MI-2` | Mixed Heavy Industrial District |
| `NC` | Neighborhood Commercial District (Sec. 35-310.08) |
| `O-1` | Office District (Sec. 35-310.09) |
| `O-1.5` | Mid-Rise Office District |
| `O-2` | High-Rise Office District (Sec. 35-310.09) |
| `OCL` | Outside City Limits |
| `R-1` | Single-Family Residential District (Sec. 35-310.05a) |
| `R-2` | Single-Family Residential District (Sec. 35-310.05a) |
| `R-20` | Residential Single-Family District (Sec. 35-310.04) |
| `R-3` | Residential Single-Family |
| `R-4` | Residential Single-Family District (Sec. 35-310.05) |
| `R-5` | Residential Single-Family District (Sec. 35-310.05) |
| `R-6` | Residential Single-Family District (Sec. 35-310.05) |
| `RD` | Rural Development |
| `RE` | Residential Estate District (Sec. 35-310.03) |
| `RM-4` | Residential Mixed District (Sec. 35-310.06) |
| `RM-5` | Residential Mixed District (Sec. 35-310.06) |
| `RM-6` | Residential Mixed District (Sec. 35-310.06) |
| `RP` | Resource Protection District (Sec. 35-310.02) |
| `UD` | Urban Development |
| `UNKNOWN` | Zone Error |
| `UZROW` | Unzoned Right of Way |

### Decoded Values: `SpecDistrict`

| Code | Meaning |
| --- | --- |
| `AE-1` | Arts & Entertainment District - 1 |
| `AE-1` | Arts and Entertainment District (Sec. 35-358) |
| `AE-2` | Arts & Entertainment District - 2 |
| `AE-2` | Arts and Entertainment District (Sec. 35-358) |
| `AE-3` | Arts & Entertainment District - 3 |
| `AE-3` | Arts and Entertainment District (Sec. 35-358) |
| `AE-4` | Arts & Entertainment District - 4 |
| `AE-4` | Arts and Entertainment District (Sec. 35-358) |
| `BP` | Business Park District (Sec. 35-347) |
| `DR` | Development Reserve (Sec. 35-352) |
| `ED` | Entertainment District (Sec. 35-348) |
| `FBZ` | Form Based Zoning |
| `FBZ` | Form Based Zoning District (Sec. 35-357) |
| `FBZ SD` | Form Based Zoning transect Specialized District zone |
| `FBZ T4` | Form Based Zoning transect General Urban zone (Sec. 35-209) |
| `FBZ T4-1` | Form Based Zoning calibrated transect General Urban zone (Sec. 35-209(d)(5)) |
| `FBZ T4-2` | Form Based Zoning calibrated transect General Urban zone (Sec. 35-209(d)(5)) |
| `FBZ T5-1` | Form Based Zoning calibrated transect Urban Center zone (Sec. 35-209(d)(5)) |
| `FBZ T5-1` | Form Based Zoning transect Urban Center zone (Sec. 35-209) |
| `FBZ T6-1` | Form Based Zoning calibrated transect Urban Core zone (Sec. 35-209(d)(5)) |
| `FBZ T6-2` | Form Based Zoning calibrated transect Urban Core zone (Sec. 35-209(d)(5)) |
| `G` | Golf Course District (Sec. 35-346) |
| `IDZ` | Infill Development Zone (Sec. 35-343) |
| `IDZ-1` | Infill Development Zone (Sec.35-343) |
| `IDZ-2` | Infill Development Zone (Sec.35-343) |
| `IDZ-3` | Infill Development Zone (Sec.35-343) |
| `MH` | Manufactured Housing District (Sec. 35-354) |
| `MHC` | Manufactured Housing Conventional District (Sec. 35-355) |
| `MHP` | Manufactured Housing Park District (Sec. 35-356) |
| `MPCD` | Master Planned Community Districts (Sec. 35-345) |
| `MR` | Military Reservation District (Sec. 35-351) |
| `MXD` | Mixed Use District (Sec. 35-341) |
| `NP-10` | Neighborhood Preservation District (Sec. 35-353) |
| `NP-15` | Neighborhood Preservation District (Sec. 35-353) |
| `NP-8` | Neighborhood Preservation District (Sec. 35-353) |
| `PUD` | Planned Unit Development District (Sec. 35-344) |
| `QD` | Quarry District (Sec. 35-350) |
| `SGD` | Sand and Gravel District (Sec. 35-349) |
| `TOD` | Transit Oriented Development District (Sec. 35-342) |

## Runnable Query Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Quick inspection
SELECT "OBJECTID", "ZoneKey", "CaseNo", "Base", "SpecDistrict", "SpecCondition"
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet')
LIMIT 10;
```

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Count features per San Antonio City Council District via cross-collection spatial join
SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/zoning-land-use/cosa-zoning/cosa-zoning.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(ST_Transform(d.geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true), c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Reproduction

```bash
uv run --python 3.13 tools/ingest_one.py --collection cosa-zoning
uv run --python 3.13 tools/enrich_all.py --collections cosa-zoning
```
