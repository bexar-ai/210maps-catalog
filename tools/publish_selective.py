#!/usr/bin/env python3
"""Selectively publish specific collection directories and root metadata to Source Cooperative.

Preserves untouched live objects in S3 by scoping the upload list strictly to explicitly
requested collection paths (via --collections and/or --manifest) and optionally root/subcatalog
navigation files (--include-root). Dry-run by default; pass --confirm to upload.
"""

import argparse
import json
from pathlib import Path
import sys
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from publish import (  # noqa: E402
    CONFIG,
    Upload,
    aws_session,
    content_type_for,
    is_unchanged,
    load_config,
    remote_index,
    split_s3_uri,
    upload_all,
)

ROOT = Path(__file__).resolve().parent.parent
ROOT_FILENAMES = ("catalog.json", "index.json", "README.md", "AGENTS.md", "UPSTREAM_BUGS.md")
SUBCAT_FILENAMES = ("catalog.json", "README.md", "AGENTS.md")


def _norm_rel_path(raw_path: str) -> str:
    norm = raw_path.strip().rstrip("/")
    marker = "/catalog/"
    if marker in norm:
        norm = norm.split(marker, 1)[1]
    return norm.lstrip("/")


def load_manifest_paths(manifest_path: Path) -> list[str]:
    """Extract normalized '<subcatalog>/<collection_id>' paths from a manifest JSON."""
    raw = json.loads(manifest_path.read_text())
    out: list[str] = []

    def _add(item: Any) -> None:
        if isinstance(item, str):
            norm = _norm_rel_path(item)
            if norm:
                out.append(norm)
        elif isinstance(item, dict):
            if item.get("path"):
                out.append(_norm_rel_path(str(item["path"])))
            elif item.get("subcatalog") and (item.get("collection_id") or item.get("id")):
                cid = item.get("collection_id") or item.get("id")
                out.append(f"{item['subcatalog']}/{cid}".strip("/"))

    if isinstance(raw, list):
        for x in raw:
            _add(x)
    elif isinstance(raw, dict):
        for key in ("collections", "paths", "items", "details"):
            val = raw.get(key)
            if isinstance(val, list):
                for x in val:
                    _add(x)
                break
    return out


def collect_selective_uploads(
    publish_dir: Path,
    key_prefix: str,
    collection_paths: list[str],
    include_root: bool,
    only_docs: bool = False,
) -> list[Upload]:
    """Build deduplicated Upload list scoped strictly to selected collections (+ optional root)."""
    seen: dict[str, Upload] = {}

    def _add_file(local_path: Path) -> None:
        if not local_path.is_file() or local_path.name.startswith("."):
            return
        rel = local_path.relative_to(publish_dir).as_posix()
        key = f"{key_prefix}/{rel}" if key_prefix else rel
        if key not in seen:
            seen[key] = Upload(local=local_path, key=key, content_type=content_type_for(local_path))

    if only_docs:
        for f in sorted(publish_dir.rglob("*.md")):
            if f.is_file() and not any(p.startswith(".") for p in f.relative_to(publish_dir).parts):
                _add_file(f)
        return [seen[k] for k in sorted(seen)]

    if include_root:
        for fname in ROOT_FILENAMES:
            _add_file(publish_dir / fname)
        assets_dir = publish_dir / "_assets"
        if assets_dir.is_dir():
            for f in sorted(assets_dir.rglob("*")):
                if f.is_file() and not any(p.startswith(".") for p in f.relative_to(publish_dir).parts):
                    _add_file(f)
        for sub_dir in sorted(publish_dir.iterdir()):
            if not sub_dir.is_dir() or sub_dir.name.startswith(".") or sub_dir.name == "_assets":
                continue
            for fname in SUBCAT_FILENAMES:
                _add_file(sub_dir / fname)

    for rel_coll in collection_paths:
        coll_dir = publish_dir / rel_coll
        if not coll_dir.is_dir():
            raise SystemExit(f"Collection directory not found: {coll_dir}")
        for f in sorted(coll_dir.rglob("*")):
            if f.is_file() and not any(p.startswith(".") for p in f.relative_to(publish_dir).parts):
                _add_file(f)

    return [seen[k] for k in sorted(seen)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Selectively sync named 210maps collections and/or root metadata to Source Cooperative."
    )
    parser.add_argument(
        "--collections",
        action="append",
        default=[],
        help="Comma-separated '<subcatalog>/<collection_id>' paths (repeatable).",
    )
    parser.add_argument(
        "--manifest",
        action="append",
        type=Path,
        default=[],
        help="Path to a manifest JSON listing collections to publish (repeatable).",
    )
    parser.add_argument(
        "--include-root",
        action="store_true",
        help="Also publish root & subcatalog catalog.json/index.json/README.md/AGENTS.md/UPSTREAM_BUGS.md/_assets.",
    )
    parser.add_argument(
        "--only-docs",
        action="store_true",
        help="Publish only Markdown documentation files (*.md) under catalog/ without touching data or JSON assets.",
    )
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--confirm", action="store_true", help="Upload changes; without this flag, dry-run only.")
    parser.add_argument("--force", action="store_true", help="Re-upload selected files even if size+MD5 match.")
    args = parser.parse_args(argv)

    coll_paths: list[str] = []
    for raw in args.collections:
        for item in raw.split(","):
            norm = item.strip().strip("/")
            if norm:
                coll_paths.append(norm)
    for mp in args.manifest:
        coll_paths.extend(load_manifest_paths(mp))
    # Deduplicate preserving order
    coll_paths = list(dict.fromkeys(coll_paths))

    if not coll_paths and not args.include_root and not args.only_docs:
        parser.error("Specify at least one --collections / --manifest, --include-root, or --only-docs.")

    config = load_config(args.config)
    publish_dir = (ROOT / config["publish_dir"]).resolve()
    bucket, key_prefix = split_s3_uri(config["write_prefix"])

    desired = collect_selective_uploads(
        publish_dir, key_prefix, coll_paths, args.include_root, only_docs=args.only_docs
    )
    print(f"publish_dir: {config['publish_dir']}")
    print(f"target:      {config['write_prefix']}")
    print(f"scope:       {len(coll_paths)} collection(s), include_root={args.include_root}, only_docs={args.only_docs}")
    if config.get("profile"):
        print(f"aws profile: {config['profile']}")

    remote: dict[str, tuple[int, str]] = {} if args.force else remote_index(bucket, key_prefix, config)
    to_upload = desired if args.force else [u for u in desired if not is_unchanged(u, remote)]
    total_mb = sum(u.local.stat().st_size for u in to_upload) / 1e6
    print(f"{len(desired)} scoped file(s), {len(to_upload)} to upload ({total_mb:.2f} MB)")

    if not args.confirm:
        for u in to_upload[:30]:
            print(f"  + {u.key}  ({u.content_type}, {u.local.stat().st_size / 1e6:.2f} MB)")
        if len(to_upload) > 30:
            print(f"  ... and {len(to_upload) - 30} more")
        if to_upload:
            print("\ndry run. Re-run with --confirm to upload.")
        return 0

    if not to_upload:
        print("nothing to upload.")
        return 0

    session = aws_session(config)
    failed = upload_all(session, bucket, to_upload)
    if failed:
        sys.exit(f"{len(failed)} upload(s) failed.")
    print(f"\nuploaded {len(to_upload)} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
