# Repository Guide — `210maps-catalog`

This repository manages the metadata, ingestion tools, and validation gates for the **210maps** San Antonio Open Data Portolan catalog (`v0.3.0`).

## Publication Model

- Metadata (`catalog/**`) is tracked in Git and synced 1:1 to `s3://isaaccorley/210maps` on Source Cooperative via `tools/publish.py --confirm` (using `~/.aws/config` profile `source-coop-ftw-upload` with endpoint `https://data.source.coop`).
- Large data assets (`*.parquet`, `*.pmtiles`) live beside their `collection.json` locally (gitignored) and publish to the same prefix on Source Cooperative. Do not mix `portolan push` and `tools/publish.py` on the same catalog; this repository uses `tools/publish.py`.
- `tools/publish.py` never deletes remote objects. Prune stale objects explicitly after verifying against a diff.

## Rules

- Do not use `from __future__ import annotations` in Python files.
- Keep `catalog/` conformant with Portolan `v0.3.0` (`rashid check catalog/` must pass with zero errors).
- Run `python3 tests/run_all.py` before committing or publishing.
- Every factual claim in `catalog/**/README.md` and `catalog/**/AGENTS.md` must be attested, researched with a link, or derived from the full published dataset.
