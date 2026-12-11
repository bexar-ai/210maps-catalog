#!/usr/bin/env python3
"""Check all 154 upstream San Antonio open data endpoints for changes vs tools/sources.json.

Probes cheaply without downloading full datasets:
  - arcgis_rest: ?f=json (editingInfo.dataLastEditDate / lastEditDate) + returnCountOnly=true
  - ckan_s3 / ckan_s3_multi: Range: bytes=0-0 GET (Last-Modified + Content-Range total size)
  - ckan_datastore: CKAN API datastore_search?resource_id=<id>&limit=0 (result.total)

Outputs a Markdown summary grouped by subcatalog with exact refresh commands.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCES = ROOT / "tools" / "sources.json"
CONTENT_RANGE_TOTAL_RE = re.compile(r"/(\d+)\s*$")
DATASTORE_RID_RE = re.compile(r"/datastore/dump/([0-9a-fA-F-]+)")


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fmt_epoch_ms(ms: int | None) -> str:
    if ms is None:
        return "—"
    try:
        return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    except (OSError, OverflowError, ValueError):
        return str(ms)


def http_get_retry(
    client: httpx.Client,
    url: str,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    attempts: int = 3,
) -> httpx.Response:
    last_exc: Exception | None = None
    for i in range(1, attempts + 1):
        try:
            resp = client.get(url, params=params, headers=headers)
            if resp.status_code in (429, 500, 502, 503, 504):
                raise httpx.HTTPStatusError(
                    f"HTTP {resp.status_code}", request=resp.request, response=resp
                )
            resp.raise_for_status()
            return resp
        except Exception as exc:
            last_exc = exc
            if i < attempts:
                time.sleep(min(1.5 * i, 6.0))
    raise RuntimeError(f"GET {url} failed: {last_exc}")


def probe_entry(entry: dict[str, Any]) -> dict[str, Any]:
    src_type = entry["source_type"]
    urls: list[str] = entry["urls"]
    cid = entry["collection_id"]

    with httpx.Client(timeout=30.0, follow_redirects=True) as client:
        try:
            if src_type == "arcgis_rest":
                u = urls[0].rstrip("/")
                meta = http_get_retry(client, u, params={"f": "json"}).json()
                editing = meta.get("editingInfo") or {}
                last_edit_ms = editing.get("dataLastEditDate") or editing.get("lastEditDate")
                cnt_json = http_get_retry(
                    client,
                    f"{u}/query",
                    params={"where": "1=1", "returnCountOnly": "true", "f": "json"},
                ).json()
                feat_count = cnt_json.get("count")
                return {
                    "collection_id": cid,
                    "ok": True,
                    "signal": {
                        "editing_last_edit_ms": int(last_edit_ms) if last_edit_ms is not None else None,
                        "feature_count": int(feat_count) if feat_count is not None else None,
                    },
                }

            if src_type in ("ckan_s3", "ckan_s3_multi"):
                resources: list[dict[str, Any]] = []
                for u in urls:
                    resp = http_get_retry(client, u, headers={"Range": "bytes=0-0"})
                    last_mod = resp.headers.get("last-modified")
                    c_range = resp.headers.get("content-range") or ""
                    m = CONTENT_RANGE_TOTAL_RE.search(c_range)
                    total_bytes = int(m.group(1)) if m else None
                    if total_bytes is None and resp.headers.get("content-length"):
                        try:
                            total_bytes = int(resp.headers["content-length"])
                        except ValueError:
                            total_bytes = None
                    resources.append({
                        "url": u,
                        "last_modified": last_mod,
                        "content_length": total_bytes,
                    })
                return {
                    "collection_id": cid,
                    "ok": True,
                    "signal": {
                        "last_modified": [r["last_modified"] for r in resources],
                        "content_length": sum((r["content_length"] or 0) for r in resources),
                        "resources": resources,
                    },
                }

            if src_type == "ckan_datastore":
                counts: list[dict[str, Any]] = []
                for u in urls:
                    m = DATASTORE_RID_RE.search(u)
                    if not m:
                        raise RuntimeError(f"Cannot extract resource_id from {u}")
                    rid = m.group(1)
                    api_url = "https://data.sanantonio.gov/api/3/action/datastore_search"
                    data = http_get_retry(client, api_url, params={"resource_id": rid, "limit": 0}).json()
                    total = (data.get("result") or {}).get("total")
                    counts.append({"resource_id": rid, "total": int(total) if total is not None else None})
                return {
                    "collection_id": cid,
                    "ok": True,
                    "signal": {
                        "feature_count": sum((c["total"] or 0) for c in counts),
                        "datastore_resources": counts,
                    },
                }

            return {"collection_id": cid, "ok": False, "error": f"Unknown source_type: {src_type}"}
        except Exception as exc:
            return {"collection_id": cid, "ok": False, "error": str(exc)}


def detect_change(entry: dict[str, Any], live_signal: dict[str, Any]) -> tuple[bool, str]:
    base = entry.get("baseline") or {}
    src_type = entry["source_type"]

    if src_type == "arcgis_rest":
        old_ms = base.get("editing_last_edit_ms")
        new_ms = live_signal.get("editing_last_edit_ms")
        old_cnt = base.get("feature_count")
        new_cnt = live_signal.get("feature_count")
        diffs: list[str] = []
        if old_ms != new_ms and new_ms is not None:
            diffs.append(f"last edit `{fmt_epoch_ms(old_ms)}` -> `{fmt_epoch_ms(new_ms)}`")
        if old_cnt != new_cnt and new_cnt is not None:
            diffs.append(f"features `{old_cnt:,}` -> `{new_cnt:,}`" if isinstance(old_cnt, int) else f"features `{old_cnt}` -> `{new_cnt}`")
        return (bool(diffs), "; ".join(diffs))

    if src_type in ("ckan_s3", "ckan_s3_multi"):
        old_lm = base.get("last_modified")
        new_lm = live_signal.get("last_modified")
        old_sz = base.get("content_length")
        new_sz = live_signal.get("content_length")
        diffs = []
        if old_lm != new_lm and new_lm:
            diffs.append(f"Last-Modified `{old_lm}` -> `{new_lm}`")
        if old_sz != new_sz and new_sz is not None:
            diffs.append(f"bytes `{old_sz:,}` -> `{new_sz:,}`" if isinstance(old_sz, int) else f"bytes `{old_sz}` -> `{new_sz}`")
        return (bool(diffs), "; ".join(diffs))

    if src_type == "ckan_datastore":
        old_cnt = base.get("feature_count")
        new_cnt = live_signal.get("feature_count")
        if old_cnt != new_cnt and new_cnt is not None:
            return (True, f"rows `{old_cnt}` -> `{new_cnt}`")
        return (False, "")

    return (False, "")


def init_baseline(
    plan_path: Path | None, catalog_root: Path, out_path: Path, workers: int
) -> dict[str, Any]:
    if plan_path is not None:
        raw_items = json.loads(plan_path.read_text())["collections"]
    elif out_path.exists():
        raw_items = json.loads(out_path.read_text())["sources"]
    else:
        raise SystemExit(f"Provide --plan <catalog_plan.json> when {out_path} does not exist.")

    entries: list[dict[str, Any]] = []
    for c in raw_items:
        coll_json = catalog_root / c["subcatalog"] / c["collection_id"] / "collection.json"
        updated = None
        if coll_json.exists():
            updated = json.loads(coll_json.read_text()).get("updated")
        entries.append({
            "subcatalog": c["subcatalog"],
            "collection_id": c["collection_id"],
            "title": c["title"],
            "source_type": c["source_type"],
            "urls": c["urls"],
            "updated": updated,
            "baseline": {},
        })

    print(f"Probing {len(entries)} upstream sources with {workers} workers to record baseline...")
    probe_map: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(probe_entry, e): e["collection_id"] for e in entries}
        for fut in as_completed(futs):
            res = fut.result()
            probe_map[res["collection_id"]] = res
            if not res["ok"]:
                errors.append(f"{res['collection_id']}: {res.get('error')}")

    for e in entries:
        res = probe_map[e["collection_id"]]
        if res["ok"]:
            e["baseline"] = res["signal"]
        else:
            e["baseline"] = {"probe_error": res.get("error")}

    payload = {
        "generated_at_utc": utc_now_iso(),
        "total_collections": len(entries),
        "probe_errors": len(errors),
        "sources": sorted(entries, key=lambda x: (x["subcatalog"], x["collection_id"])),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {out_path} ({len(entries)} collections, {len(errors)} probe error(s)).")
    for err in errors:
        print(f"  WARN: {err}", file=sys.stderr)
    return payload


def render_markdown_report(
    checked_at: str,
    total: int,
    changed: list[dict[str, Any]],
    errors: list[dict[str, Any]],
) -> str:
    lines: list[str] = [
        "# Upstream San Antonio Open Data Update Report",
        "",
        f"Checked **{total}** upstream collections on `{checked_at}`.",
        f"- **Changed:** {len(changed)}",
        f"- **Unchanged:** {total - len(changed) - len(errors)}",
        f"- **Probe errors:** {len(errors)}",
        "",
    ]

    if changed:
        by_sub: dict[str, list[dict[str, Any]]] = {}
        for item in changed:
            by_sub.setdefault(item["subcatalog"], []).append(item)

        lines.append("## Changed Collections")
        lines.append("")
        for subcat in sorted(by_sub):
            lines.append(f"### `{subcat}` ({len(by_sub[subcat])})")
            lines.append("")
            lines.append("| Collection | Source Type | Detected Change |")
            lines.append("| --- | --- | --- |")
            for item in sorted(by_sub[subcat], key=lambda x: x["collection_id"]):
                lines.append(
                    f"| `{item['collection_id']}` ({item['title']}) | `{item['source_type']}` | {item['diff']} |"
                )
            lines.append("")

        changed_ids = [c["collection_id"] for c in sorted(changed, key=lambda x: (x["subcatalog"], x["collection_id"]))]
        ingest_cmds = " && \\\n".join(
            f"  uv run --python 3.13 tools/ingest_one.py --collection {cid} --skip-sync"
            for cid in changed_ids
        )
        csv_ids = ",".join(changed_ids)
        lines.extend([
            "## Refresh Commands",
            "",
            "Run from the `210maps-catalog` repository root after authenticating (`source-coop auth login`):",
            "",
            "```bash",
            f"{ingest_cmds} && \\",
            f"  uv run --python 3.13 tools/enrich_all.py --collections {csv_ids} && \\",
            f"  uv run --python 3.13 tools/generate_styles.py --collections {csv_ids} --render-thumbnails && \\",
            "  uv run --python 3.13 tools/sync_catalog.py && \\",
            "  rashid check catalog/ --summary && \\",
            "  uv run --python 3.13 tools/publish.py --confirm && \\",
            "  uv run --python 3.13 tools/check_upstream_updates.py --init-baseline",
            "```",
            "",
        ])
    else:
        lines.append("All reachable upstream collections match the recorded baseline in `tools/sources.json`.")
        lines.append("")

    if errors:
        lines.append("## Probe Errors")
        lines.append("")
        for err in sorted(errors, key=lambda x: x["collection_id"]):
            lines.append(f"- `{err['subcatalog']}/{err['collection_id']}`: `{err['error']}`")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe upstream San Antonio sources for catalog updates.")
    parser.add_argument("--sources", type=Path, default=DEFAULT_SOURCES)
    parser.add_argument(
        "--plan",
        type=Path,
        default=None,
        help="Optional catalog_plan.json when bootstrapping tools/sources.json from scratch.",
    )
    parser.add_argument("--catalog-root", type=Path, default=ROOT / "catalog")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent probe workers.")
    parser.add_argument("--init-baseline", action="store_true", help="Generate/refresh tools/sources.json from live probes.")
    parser.add_argument("--dry-run", action="store_true", help="Print Markdown report to stdout without side effects.")
    parser.add_argument("--write-report", type=Path, default=None, help="Write Markdown report to this path.")
    parser.add_argument("--json-out", type=Path, default=None, help="Write machine-readable JSON summary to this path.")
    args = parser.parse_args()

    if args.init_baseline:
        init_baseline(args.plan, args.catalog_root, args.sources, args.workers)
        return 0

    src_doc = json.loads(args.sources.read_text())
    sources: list[dict[str, Any]] = src_doc["sources"]

    changed: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(probe_entry, e): e for e in sources}
        for fut in as_completed(futs):
            entry = futs[fut]
            res = fut.result()
            if not res["ok"]:
                errors.append({
                    "subcatalog": entry["subcatalog"],
                    "collection_id": entry["collection_id"],
                    "error": res.get("error"),
                })
                continue
            is_changed, diff_str = detect_change(entry, res["signal"])
            if is_changed:
                changed.append({
                    "subcatalog": entry["subcatalog"],
                    "collection_id": entry["collection_id"],
                    "title": entry["title"],
                    "source_type": entry["source_type"],
                    "diff": diff_str,
                    "live_signal": res["signal"],
                })

    checked_at = utc_now_iso()
    report_md = render_markdown_report(checked_at, len(sources), changed, errors)

    if args.write_report is not None:
        args.write_report.parent.mkdir(parents=True, exist_ok=True)
        args.write_report.write_text(report_md)

    summary = {
        "checked_at_utc": checked_at,
        "total": len(sources),
        "changed_count": len(changed),
        "unchanged_count": len(sources) - len(changed) - len(errors),
        "error_count": len(errors),
        "changed": changed,
        "errors": errors,
    }
    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(summary, indent=2) + "\n")

    if args.dry_run or args.write_report is None:
        print(report_md)
    else:
        print(
            f"Checked {len(sources)} sources: {len(changed)} changed, "
            f"{len(sources) - len(changed) - len(errors)} unchanged, {len(errors)} error(s)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
