# San Antonio & Bexar County Cloud-Native Gazetteer & Address Index

**[Open in data browser](https://210maps.com/#/boundaries/bexar-gazetteer/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

Cloud-native [STAC Gazetteer v1.0.0](https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json) index covering **997,118** addresses, streets, subdivisions, neighborhoods, districts, ZIP codes, schools, parks, libraries, and historic landmarks across San Antonio and Bexar County, Texas.

## Index Layout

- **File:** `bexar-gazetteer.parquet` (26.47 MB, ZSTD)
- **Sort:** `name_norm` (byte-wise UTF-8 ascending, `nfd-strip-marks-lower/1`), `level`
- **Row groups:** 244 row groups of 4,096 rows (avg ~106 KB/group)
- **Parquet footer metadata:** 210,510 bytes

## Quick Start (DuckDB)

```sql
SELECT name, class, parent_name, bbox
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/bexar-gazetteer/bexar-gazetteer.parquet')
WHERE name_norm >= '300 alamo' AND name_norm < '300 alamo~'
LIMIT 10;
```
