#!/usr/bin/env python3
"""Download live hot Parquets from Source Cooperative and repartition for fast DuckDB-WASM pushdown.

Always pulls live `.parquet` and `collection.json` from `https://data.source.coop/isaaccorley/210maps/`
(plus syncs any differing live `.pmtiles`/style files) so stale local copies never overwrite live data.
"""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

import duckdb
import geoparquet_io as gpio
import httpx
import pyarrow.parquet as pq
from pyproj import Transformer

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "catalog"
LIVE_BASE = "https://data.source.coop/isaaccorley/210maps"
DEFAULT_MANIFEST = ROOT / "work" / "manifest_repack.json"

# 300 Alamo Plaza (Downtown San Antonio, TX 78205)
ALAMO_LON, ALAMO_LAT = -98.4861, 29.4260
_T2278 = Transformer.from_crs("EPSG:4326", "EPSG:2278", always_xy=True)
ALAMO_X2278, ALAMO_Y2278 = _T2278.transform(ALAMO_LON, ALAMO_LAT)

REPACK_SPECS: list[dict[str, Any]] = [
    {
        "subcatalog": "zoning-land-use",
        "collection_id": "cosa-zoning",
        "kind": "spatial",
        "row_group_rows": 8_192,
        "probe_mode": "point",
        "probe_cols": [
            "geometry",
            "bbox.xmin",
            "bbox.xmax",
            "bbox.ymin",
            "bbox.ymax",
            "Zoning",
            "Base",
            "BaseDescription",
            "SpecDistrict",
        ],
    },
    {
        "subcatalog": "city-services-permits",
        "collection_id": "service-calls-311",
        "kind": "spatial",
        "row_group_rows": 8_192,
        "probe_mode": "halfmi",
        "probe_cols": [
            "geometry",
            "bbox.xmin",
            "bbox.xmax",
            "bbox.ymin",
            "bbox.ymax",
            "Category",
            "TYPENAME",
            "CASESTATUS",
            "OPENEDDATETIME",
        ],
    },
    {
        "subcatalog": "city-services-permits",
        "collection_id": "building-permits",
        "kind": "spatial",
        "row_group_rows": 8_192,
        "probe_mode": "halfmi",
        "probe_cols": [
            "geometry",
            "bbox.xmin",
            "bbox.xmax",
            "bbox.ymin",
            "bbox.ymax",
            "PERMIT TYPE",
            "WORK TYPE",
            "DATE ISSUED",
            "DECLARED VALUATION",
        ],
    },
    {
        "subcatalog": "city-services-permits",
        "collection_id": "addresses",
        "kind": "spatial",
        "row_group_rows": 8_192,
        "probe_mode": "quartermi",
        "probe_cols": [
            "geometry",
            "bbox.xmin",
            "bbox.xmax",
            "bbox.ymin",
            "bbox.ymax",
            "FullAddr",
            "ZIP",
        ],
    },
    {
        "subcatalog": "public-safety",
        "collection_id": "sapd-offenses",
        "kind": "tabular",
        "row_group_rows": 16_384,
        "sort_cols": ["Zip_Code", "Report_Date"],
        "zip_col": "Zip_Code",
        "zip_val": "78205",
        "probe_cols": ["Zip_Code", "Report_Date", "NIBRS_Code_Name"],
    },
    {
        "subcatalog": "public-safety",
        "collection_id": "sapd-calls-for-service",
        "kind": "tabular",
        "row_group_rows": 16_384,
        "sort_cols": ["Postal_Code", "Response_Date"],
        "zip_col": "Postal_Code",
        "zip_val": "78205",
        "probe_cols": ["Postal_Code", "Response_Date", "Problem"],
    },
    {
        "subcatalog": "public-safety",
        "collection_id": "safd-calls-for-service",
        "kind": "tabular",
        "row_group_rows": 16_384,
        "sort_cols": ["zip_code", "time_phonepickup"],
        "zip_col": "zip_code",
        "zip_val": 78205,
        "probe_cols": ["zip_code", "time_phonepickup", "problem_group_dash"],
    },
]


def sha256_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def download_stream(client: httpx.Client, url: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    total = 0
    with client.stream("GET", url) as resp:
        resp.raise_for_status()
        with tmp.open("wb") as f:
            for chunk in resp.iter_bytes(chunk_size=1 << 20):
                f.write(chunk)
                total += len(chunk)
    tmp.replace(dest)
    return total


def measure_parquet(path: Path, spec: dict[str, Any]) -> dict[str, Any]:
    pf = pq.ParquetFile(path)
    md = pf.metadata
    idx = {md.schema.column(i).path: i for i in range(md.num_columns)}
    q_idx = [idx[c] for c in spec["probe_cols"] if c in idx]
    kv = {k.decode(): v.decode() for k, v in (md.metadata or {}).items()}
    has_geo = "geo" in kv

    matched_rgs = 0
    matched_full_bytes = 0
    matched_pruned_bytes = 0

    if spec["kind"] == "spatial":
        r_ft = 0.0 if spec["probe_mode"] == "point" else (2640.0 if spec["probe_mode"] == "halfmi" else 1320.0)
        for rgi in range(md.num_row_groups):
            rg = md.row_group(rgi)
            s_xmin = rg.column(idx["bbox.xmin"]).statistics
            s_xmax = rg.column(idx["bbox.xmax"]).statistics
            s_ymin = rg.column(idx["bbox.ymin"]).statistics
            s_ymax = rg.column(idx["bbox.ymax"]).statistics
            if (
                s_xmin
                and s_xmin.has_min_max
                and s_xmin.min <= ALAMO_X2278 + r_ft
                and s_xmax.max >= ALAMO_X2278 - r_ft
                and s_ymin.min <= ALAMO_Y2278 + r_ft
                and s_ymax.max >= ALAMO_Y2278 - r_ft
            ):
                matched_rgs += 1
                matched_full_bytes += sum(rg.column(ci).total_compressed_size for ci in range(rg.num_columns))
                matched_pruned_bytes += sum(rg.column(ci).total_compressed_size for ci in q_idx)
    else:
        zidx = idx[spec["zip_col"]]
        zval = spec["zip_val"]
        for rgi in range(md.num_row_groups):
            rg = md.row_group(rgi)
            st = rg.column(zidx).statistics
            if st is None or not st.has_min_max:
                hit = True
            elif isinstance(zval, int):
                hit = int(st.min) <= zval <= int(st.max)
            else:
                hit = str(st.min) <= str(zval) <= str(st.max)
            if hit:
                matched_rgs += 1
                matched_full_bytes += sum(rg.column(ci).total_compressed_size for ci in range(rg.num_columns))
                matched_pruned_bytes += sum(rg.column(ci).total_compressed_size for ci in q_idx)

    return {
        "file_bytes": path.stat().st_size,
        "file_mb": round(path.stat().st_size / 1e6, 2),
        "rows": md.num_rows,
        "num_row_groups": md.num_row_groups,
        "has_geo_metadata": has_geo,
        "has_bbox": "bbox.xmin" in idx,
        "alamo_matched_rgs": f"{matched_rgs}/{md.num_row_groups}",
        "alamo_full_kb": round(matched_full_bytes / 1024, 1),
        "alamo_pruned_kb": round(matched_pruned_bytes / 1024, 1),
    }


def clean_collection_json(coll: dict[str, Any], subcat: str, cid: str, data_path: Path) -> dict[str, Any]:
    # Update data asset size & multihash checksum
    data_asset = (coll.get("assets") or {}).get("data")
    if data_asset is not None:
        data_asset["file:size"] = data_path.stat().st_size
        data_asset["file:checksum"] = sha256_multihash(data_path)

    # Normalize host provider to Isaac Corley
    providers = coll.get("providers") or []
    host_updated = False
    for prov in providers:
        if isinstance(prov, dict) and "host" in (prov.get("roles") or []):
            prov["name"] = "Isaac Corley"
            prov["roles"] = ["host"]
            prov["url"] = "https://isaac.earth"
            prov.pop("email", None)
            host_updated = True
    if not host_updated:
        providers.append({
            "name": "Isaac Corley",
            "roles": ["host"],
            "url": "https://isaac.earth",
        })
    coll["providers"] = providers

    # Normalize links
    rel_json = f"{subcat}/{cid}/collection.json"
    for lnk in coll.get("links") or []:
        rel = lnk.get("rel")
        href = lnk.get("href") or ""
        if rel == "alternate" and "210maps" in href:
            lnk["href"] = f"https://210maps.com/#/{rel_json}"
        elif rel == "vcs":
            lnk["href"] = "https://github.com/isaaccorley/210maps-catalog"
        elif rel == "issues":
            lnk["href"] = "https://github.com/isaaccorley/210maps-catalog/issues"
        elif rel == "about":
            lnk["href"] = "https://source.coop/isaaccorley/210maps"

    # Normalize legacy browser/repo URLs in description
    if isinstance(coll.get("description"), str):
        desc = re.sub(r"https://[^/\s)]+/210maps/", "https://210maps.com/", coll["description"])
        desc = re.sub(
            r"https://github\.com/[^/\s)]+/210maps-catalog",
            "https://github.com/isaaccorley/210maps-catalog",
            desc,
        )
        coll["description"] = desc
    return coll


def repack_one(
    client: httpx.Client,
    spec: dict[str, Any],
    catalog_root: Path,
    tmp_dir: Path,
) -> dict[str, Any]:
    subcat = spec["subcatalog"]
    cid = spec["collection_id"]
    rel_dir = f"{subcat}/{cid}"
    coll_dir = catalog_root / subcat / cid
    coll_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n=== Repacking {rel_dir} ({spec['kind']}, rg={spec['row_group_rows']}) ===")
    live_coll = client.get(f"{LIVE_BASE}/{rel_dir}/collection.json")
    live_coll.raise_for_status()
    coll = live_coll.json()

    # Sync any non-data local assets (pmtiles, styles, thumbnails) whose live size differs so rashid stays 100% green
    for akey, asset in (coll.get("assets") or {}).items():
        if akey == "data":
            continue
        href = asset.get("href") or ""
        if not href or "://" in href:
            continue
        local_f = (coll_dir / href).resolve()
        expected_sz = asset.get("file:size")
        if not local_f.exists() or (expected_sz is not None and local_f.stat().st_size != expected_sz):
            asset_url = f"{LIVE_BASE}/{rel_dir}/{href.lstrip('./')}"
            print(f"  Syncing live asset {akey}: {href}")
            download_stream(client, asset_url, local_f)

    # Download live Parquet to temp
    data_href = (coll.get("assets") or {}).get("data", {}).get("href") or f"./{cid}.parquet"
    data_name = Path(data_href).name
    live_pq_url = f"{LIVE_BASE}/{rel_dir}/{data_name}"
    live_tmp = tmp_dir / f"{cid}.live.parquet"
    print(f"  Downloading live {live_pq_url} ...")
    download_stream(client, live_pq_url, live_tmp)
    before = measure_parquet(live_tmp, spec)
    print(f"  BEFORE: {before}")

    out_pq = coll_dir / data_name
    if spec["kind"] == "spatial":
        tbl = gpio.read(str(live_tmp))
        if "bbox" not in tbl.column_names:
            tbl = tbl.add_bbox()
        tbl = tbl.sort_hilbert()
        tbl.write(
            str(out_pq),
            compression="ZSTD",
            row_group_rows=spec["row_group_rows"],
            geoparquet_version="1.1",
            overwrite=True,
        )
    else:
        order_clause = ", ".join(f'"{c}" ASC NULLS LAST' for c in spec["sort_cols"])
        p_in = str(live_tmp).replace("'", "''")
        p_out = str(out_pq).replace("'", "''")
        con = duckdb.connect(":memory:")
        con.execute(
            f"COPY (SELECT * FROM read_parquet('{p_in}') ORDER BY {order_clause}) "
            f"TO '{p_out}' (FORMAT PARQUET, COMPRESSION ZSTD, ROW_GROUP_SIZE {spec['row_group_rows']});"
        )
        con.close()

    after = measure_parquet(out_pq, spec)
    print(f"  AFTER:  {after}")

    # Strict 100% row-count parity check
    if after["rows"] != before["rows"]:
        raise RuntimeError(f"Row parity failed for {rel_dir}: before={before['rows']} after={after['rows']}")
    if spec["kind"] == "spatial" and (not after["has_geo_metadata"] or not after["has_bbox"]):
        raise RuntimeError(f"GeoParquet 1.1 metadata/bbox missing after repack on {rel_dir}")

    coll = clean_collection_json(coll, subcat, cid, out_pq)
    coll_path = coll_dir / "collection.json"
    coll_path.write_text(json.dumps(coll, indent=2, ensure_ascii=False) + "\n")

    # Validate collection JSON + asset existence/checksums via stac_utils + rashid at catalog root at end
    proc = subprocess.run(
        ["rashid", "check", str(coll_dir)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        # rashid requires a catalog root; verify our collection specifically via catalog root check below
        if "not a directory" in proc.stdout or "no catalog.json" in proc.stdout.lower() or "PTL-GEN-000" in proc.stdout:
            rashid_ok = None
        else:
            raise RuntimeError(f"rashid check failed on {coll_dir}:\n{proc.stdout}\n{proc.stderr}")
    else:
        rashid_ok = True
        print(f"  rashid check {rel_dir}: OK (0 errors)")

    speedup = round(before["alamo_pruned_kb"] / max(after["alamo_pruned_kb"], 0.1), 1)
    return {
        "path": rel_dir,
        "subcatalog": subcat,
        "collection_id": cid,
        "kind": spec["kind"],
        "row_group_rows": spec["row_group_rows"],
        "sort_cols": spec.get("sort_cols") or ["hilbert"],
        "row_parity_ok": True,
        "rashid_ok": rashid_ok,
        "before": before,
        "after": after,
        "alamo_pruned_byte_reduction_x": speedup,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Repartition 7 hot live 210maps Parquets from Source Coop.")
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--only", type=str, default="", help="Optional comma-separated collection_ids.")
    args = parser.parse_args()

    only_set = {s.strip() for s in args.only.split(",") if s.strip()}
    specs = [s for s in REPACK_SPECS if not only_set or s["collection_id"] in only_set]
    results: list[dict[str, Any]] = []

    with tempfile.TemporaryDirectory(prefix="repack210_") as tmp:
        tmp_dir = Path(tmp)
        with httpx.Client(timeout=120.0, follow_redirects=True) as client:
            for spec in specs:
                results.append(repack_one(client, spec, args.catalog_root, tmp_dir))

    # Run rashid check on catalog root and verify 0 errors on all repacked collections
    r_proc = subprocess.run(
        ["rashid", "check", str(args.catalog_root), "--json"],
        capture_output=True,
        text=True,
    )
    err_by_path: dict[str, list[str]] = {}
    try:
        r_data = json.loads(r_proc.stdout)
        for diag in r_data.get("diagnostics") or []:
            if diag.get("severity") == "error":
                p_str = str(diag.get("file") or diag.get("path") or "")
                err_by_path.setdefault(p_str, []).append(f"{diag.get('rule')}: {diag.get('message')}")
    except json.JSONDecodeError:
        if r_proc.returncode != 0:
            raise RuntimeError(f"rashid check failed:\n{r_proc.stdout}\n{r_proc.stderr}")

    for item in results:
        rel = item["path"]
        hits = [msgs for fp, msgs in err_by_path.items() if rel in fp]
        if hits:
            raise RuntimeError(f"rashid errors on {rel}: {hits}")
        item["rashid_ok"] = True

    manifest = {
        "source_base": LIVE_BASE,
        "total_repacked": len(results),
        "collections": [r["path"] for r in results],
        "details": results,
    }
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"\nWrote manifest: {args.manifest} ({len(results)} collections repacked, 0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
