# AGENTS.md — TCEQ Remediation Programs (VCP, IHWCA, IOP, MSD) & Leaking Petroleum Storage Tanks (Bexar County)

Unified Bexar County environmental remediation register combining 1,843 TCEQ Leaking Petroleum Storage Tank (LPST) cases (32 open without closure date) from `hedz-nn4q` and 2,373 TCEQ Remediation Division records (Voluntary Cleanup Program VCP, Industrial & Hazardous Waste Corrective Action IHWCA, Innocent Owner/Operator IOP, Municipal Setting Designations MSD, and LPST filings) from `bssc-pq4k` (4,216 total rows).

## Direct Endpoints

- **Parquet asset:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/tceq-remediation-lpst.parquet`
- **STAC collection:** `https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/collection.json`
- **Upstream source:** `https://data.texas.gov/dataset/Leaking-Petroleum-Storage-Tank-LPST-Database/hedz-nn4q`
- **Key attribute columns:** `source_dataset`, `program_area`, `site_id`, `rn_number`, `site_name`, `site_address`, `zip`, `event_date`, `case_status`

## CRS & Spatial Conventions

- **Tabular dataset:** No geometry column. Sorted ZSTD Parquet with `ROW_GROUP_SIZE=8192` covering Bexar County (`bbox`: `[-98.806, 29.114, -98.116, 29.761]`).
- **Filtering:** Filter on indexed/sorted columns (`source_dataset`, `program_area`, `zip`) to take advantage of Parquet min/max row-group statistics.

## Quirks & Caveats

- Combines exact Bexar County slices: 1,843 LPST rows (`upper(county) = 'BEXAR'`) and 2,373 Remediation Division rows (`upper(cnty_name) = 'BEXAR'`).
- Sorted by `source_dataset`, `program_area`, `zip`, and `event_date` with `ROW_GROUP_SIZE=8192` for fast DuckDB predicate pushdown.

## Runnable Query Recipes

```sql
-- Open LPST contamination sites by Bexar ZIP code
INSTALL httpfs; LOAD httpfs;
SELECT zip, count(*) AS open_lpst_sites
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/tceq-remediation-lpst.parquet')
WHERE source_dataset = 'lpst' AND case_status = 'Open'
GROUP BY zip
ORDER BY open_lpst_sites DESC
LIMIT 15;
```

```sql
-- Recent TCEQ Remediation Division filings (VCP, IHWCA, MSD, IOP)
INSTALL httpfs; LOAD httpfs;
SELECT program_area, site_id, site_name, site_address, event_date, comm_type
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/environment-agriculture/tceq-remediation-lpst/tceq-remediation-lpst.parquet')
WHERE source_dataset = 'remediation'
ORDER BY event_date DESC NULLS LAST
LIMIT 20;
```

