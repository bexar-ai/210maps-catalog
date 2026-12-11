# 210maps-catalog

**[Open in data browser](https://210maps.com/) · [Source repository](https://github.com/isaaccorley/210maps-catalog) · [Report a problem](https://github.com/isaaccorley/210maps-catalog/issues) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

Git-backed [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data catalog for the City of San Antonio and Bexar County, Texas.

- **Published STAC root:** `https://data.source.coop/isaaccorley/210maps/catalog.json`
- **Data browser:** `https://210maps.com/`
- **Source Cooperative hosting:** `https://source.coop/isaaccorley/210maps`
- **Upstream portal bugs & caveats:** [catalog/UPSTREAM_BUGS.md](catalog/UPSTREAM_BUGS.md)

## Repository Layout

- `catalog/` — Published STAC metadata (`catalog.json`, `collection.json`), `README.md`, `AGENTS.md`, `UPSTREAM_BUGS.md`, MapLibre styles, thumbnails, and logo (large `.parquet` / `.pmtiles` data files are gitignored and synced to Source Cooperative).
- `tools/` — Ingestion (`ingest_one.py`), catalog link synchronization, and Source Cooperative publish scripts (`publish.py`, `upload_data.py`).
- `tests/` — Link, publish, STAC validity, and `rashid` Portolan v0.3.0 conformance gates.

## Commands

```bash
# Install Python toolchain
uv sync --python 3.13

# Ingest one collection from catalog_plan.json
uv run --python 3.13 tools/ingest_one.py --plan /path/to/catalog_plan.json --collection council-districts

# Validate conformance and links
rashid check catalog/
python3 tests/run_all.py

# Dry-run and publish to Source Cooperative
python3 tools/publish.py
python3 tools/publish.py --confirm
```
