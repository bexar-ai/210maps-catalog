#!/usr/bin/env python3
"""Build catalog/index.json from STAC catalog.json and collection.json files on disk.

Matches the live 210maps browser index.json contract and supports vector GeoParquet,
tabular Parquet, and Cloud-Optimized GeoTIFF (COG) raster collections across all subcatalogs
(including environment-agriculture).
"""

import argparse
import json
from pathlib import Path
import re
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "catalog"
LIVE_INDEX_URL = "https://data.source.coop/isaaccorley/210maps/index.json"

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def strip_markdown(text: str) -> str:
    clean = MD_LINK_RE.sub(r"\1", text or "")
    clean = clean.replace("`", "")
    return " ".join(clean.split()).strip()


def extract_lead(desc: str) -> str:
    clean = strip_markdown(desc)
    if not clean:
        return ""
    m = re.search(r"^(.+?[.!?])(?:\s|$)", clean)
    if m and len(m.group(1)) <= 260:
        return m.group(1)
    if len(clean) <= 220:
        return clean
    return clean[:220].rsplit(" ", 1)[0].rstrip(",;:-") + "."


def extract_crs(coll: dict[str, Any], data_asset: dict[str, Any] | None) -> str | None:
    if data_asset:
        for k in ("proj:code", "proj:epsg"):
            v = data_asset.get(k)
            if v:
                return f"EPSG:{v}" if isinstance(v, int) else str(v)
    if coll.get("proj:code"):
        return str(coll["proj:code"])
    if coll.get("proj:epsg"):
        return f"EPSG:{coll['proj:epsg']}"
    # Check table:columns geometry description for `EPSG:xxxx`
    for col in coll.get("table:columns") or []:
        if col.get("name") == "geometry":
            m = re.search(r"EPSG:\d+", col.get("description") or "")
            if m:
                return m.group(0)
    # Check summaries.proj:code
    summaries = coll.get("summaries") or {}
    if isinstance(summaries.get("proj:code"), list) and summaries["proj:code"]:
        return str(summaries["proj:code"][0])
    return None


def is_cog_asset(asset: dict[str, Any] | None) -> bool:
    if not asset:
        return False
    atype = (asset.get("type") or "").lower()
    href = (asset.get("href") or "").lower()
    return "geotiff" in atype or href.endswith((".tif", ".tiff"))


def is_spatial_collection(coll: dict[str, Any], data_asset: dict[str, Any] | None) -> bool:
    if is_cog_asset(data_asset):
        return True
    if coll.get("geoparquet:feature_count") is not None:
        return True
    if any(lnk.get("rel") == "pmtiles" for lnk in (coll.get("links") or [])):
        return True
    if any("visual" in (a.get("roles") or []) for a in (coll.get("assets") or {}).values()):
        return True
    if any(c.get("name") == "geometry" for c in (coll.get("table:columns") or [])):
        return True
    return False


def _norm_rel_path(raw_path: str) -> str:
    norm = raw_path.strip().rstrip("/")
    marker = "/catalog/"
    if marker in norm:
        norm = norm.split(marker, 1)[1]
    return norm.lstrip("/")


def _load_fresh_ids(manifest_paths: list[Path]) -> set[str]:
    fresh: set[str] = set()
    for mp in manifest_paths:
        raw = json.loads(mp.read_text())
        items: list[Any] = []
        if isinstance(raw, list):
            items = raw
        elif isinstance(raw, dict):
            for key in ("collections", "paths", "items", "details"):
                if isinstance(raw.get(key), list):
                    items = raw[key]
                    break
        for it in items:
            if isinstance(it, str):
                fresh.add(_norm_rel_path(it))
            elif isinstance(it, dict):
                if it.get("path"):
                    fresh.add(_norm_rel_path(str(it["path"])))
                elif it.get("subcatalog") and (it.get("collection_id") or it.get("id")):
                    fresh.add(f"{it['subcatalog']}/{it.get('collection_id') or it.get('id')}".strip("/"))
    return fresh


def build_index(
    catalog_root: Path,
    live_index: dict[str, Any] | None = None,
    fresh_paths: set[str] | None = None,
) -> dict[str, Any]:
    live_by_path: dict[str, dict[str, Any]] = {}
    if live_index:
        for item in live_index.get("collections") or []:
            key = f"{item.get('subcatalog')}/{item.get('id')}"
            live_by_path[key] = item
    fresh_set = fresh_paths or set()

    root_doc = json.loads((catalog_root / "catalog.json").read_text())
    subcatalogs: list[dict[str, Any]] = []
    collections: list[dict[str, Any]] = []
    total_rows = 0
    newest_updated = root_doc.get("updated") or ""

    child_links = [lnk for lnk in (root_doc.get("links") or []) if lnk.get("rel") == "child"]
    for clnk in child_links:
        sub_path = (catalog_root / clnk["href"]).resolve()
        if not sub_path.exists():
            continue
        sub_doc = json.loads(sub_path.read_text())
        sub_id = sub_doc.get("id") or sub_path.parent.name
        sub_title = sub_doc.get("title") or clnk.get("title") or sub_id
        sub_desc = strip_markdown(sub_doc.get("description") or "")
        # Trim trailing browser/AGENTS boilerplate from subcatalog description
        sub_desc = re.sub(r"\s*Browse collections in the 210maps.*$", "", sub_desc).strip()
        subcatalogs.append({
            "id": sub_id,
            "title": sub_title,
            "href": f"./{sub_id}/catalog.json",
            "description": sub_desc,
        })

        for c_child in [lnk for lnk in (sub_doc.get("links") or []) if lnk.get("rel") == "child"]:
            coll_path = (sub_path.parent / c_child["href"]).resolve()
            if not coll_path.exists():
                continue
            coll = json.loads(coll_path.read_text())
            cid = coll.get("id") or coll_path.parent.name
            assets = coll.get("assets") or {}
            data_asset = assets.get("data") or next(
                (a for a in assets.values() if "data" in (a.get("roles") or [])),
                None,
            )
            thumb_asset = assets.get("thumbnail") or next(
                (a for a in assets.values() if "thumbnail" in (a.get("roles") or [])),
                None,
            )
            spatial = is_spatial_collection(coll, data_asset)
            cog = is_cog_asset(data_asset)
            fmt = "cog" if cog else ("geoparquet" if spatial else "parquet")

            rows = coll.get("table:row_count")
            if rows is None:
                rows = coll.get("geoparquet:feature_count")
            elif cog:
                rows = None

            data_bytes = (data_asset or {}).get("file:size")
            if data_bytes is None and data_asset and data_asset.get("href") and "://" not in data_asset["href"]:
                lf = (coll_path.parent / data_asset["href"]).resolve()
                if lf.exists():
                    data_bytes = lf.stat().st_size

            rel_key = f"{sub_id}/{cid}"
            upd = coll.get("updated") or ""
            # Preserve live Source Coop rows/bytes/updated on untouched collections
            if rel_key not in fresh_set and rel_key in live_by_path:
                lv = live_by_path[rel_key]
                if lv.get("rows") is not None:
                    rows = lv["rows"]
                if lv.get("bytes") is not None:
                    data_bytes = lv["bytes"]
                if lv.get("updated"):
                    upd = lv["updated"]

            if isinstance(rows, int):
                total_rows += rows

            data_rel = None
            if data_asset and data_asset.get("href"):
                href = data_asset["href"]
                data_rel = href if "://" in href else f"./{sub_id}/{cid}/{href.lstrip('./')}"

            thumb_rel = None
            if thumb_asset and thumb_asset.get("href"):
                href = thumb_asset["href"]
                thumb_rel = href if "://" in href else f"./{sub_id}/{cid}/{href.lstrip('./')}"

            producer = next(
                (p.get("name") for p in (coll.get("providers") or []) if "producer" in (p.get("roles") or [])),
                "City of San Antonio",
            )
            full_desc = strip_markdown(coll.get("description") or "")
            # Trim standard mirrored/explore boilerplate from description while keeping core prose
            clean_desc = re.sub(r"\s*Mirrored from City of San Antonio.*$", "", full_desc).strip()
            clean_desc = re.sub(r"\s*Explore and download on the 210maps.*$", "", clean_desc).strip()

            if upd > newest_updated:
                newest_updated = upd

            bboxes = ((coll.get("extent") or {}).get("spatial") or {}).get("bbox") or []
            bbox = bboxes[0] if bboxes and isinstance(bboxes[0], list) and len(bboxes[0]) >= 4 else None

            collections.append({
                "id": cid,
                "href": f"./{sub_id}/{cid}/collection.json",
                "subcatalog": sub_id,
                "subcatalog_title": sub_title,
                "title": coll.get("title") or cid,
                "lead": extract_lead(clean_desc or full_desc),
                "description": clean_desc or full_desc,
                "keywords": coll.get("keywords") or [],
                "producer": producer,
                "license": coll.get("license") or "other",
                "spatial": spatial,
                "format": fmt,
                "crs": extract_crs(coll, data_asset) if spatial else None,
                "rows": rows,
                "bytes": data_bytes,
                "bbox": bbox,
                "data": data_rel,
                "thumbnail": thumb_rel,
                "updated": upd or None,
            })

    return {
        "id": root_doc.get("id") or "210maps",
        "title": root_doc.get("title") or "210maps — San Antonio Open Data",
        "collection_count": len(collections),
        "row_count": total_rows,
        "updated": newest_updated or None,
        "subcatalogs": subcatalogs,
        "collections": collections,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build catalog/index.json from STAC metadata on disk.")
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--out", type=Path, default=None, help="Output path (defaults to <catalog-root>/index.json).")
    parser.add_argument(
        "--merge-live-index",
        action="store_true",
        help="Preserve live rows/bytes/updated from Source Coop index.json for collections not in --fresh-manifest.",
    )
    parser.add_argument(
        "--fresh-manifest",
        action="append",
        type=Path,
        default=[],
        help="Manifest JSON(s) of newly updated/ingested collections that override live index values.",
    )
    args = parser.parse_args(argv)

    live_index = None
    if args.merge_live_index:
        resp = httpx.get(LIVE_INDEX_URL, timeout=30.0, follow_redirects=True)
        resp.raise_for_status()
        live_index = resp.json()
    fresh_paths = _load_fresh_ids(args.fresh_manifest) if args.fresh_manifest else set()

    idx = build_index(args.catalog_root, live_index=live_index, fresh_paths=fresh_paths)
    out_path = args.out or (args.catalog_root / "index.json")
    out_path.write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n")
    print(
        f"Wrote {out_path} ({idx['collection_count']} collections across {len(idx['subcatalogs'])} subcatalogs, "
        f"{idx['row_count']:,} rows)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
