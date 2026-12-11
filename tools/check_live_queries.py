#!/usr/bin/env python3
"""Execute documented DuckDB SQL queries and claim-check comments in catalog Markdown.

Reads every ```sql fence and `<!-- claim-check: ... -->` comment from catalog/**/README.md
and catalog/**/AGENTS.md. Supports running against published Source Cooperative URLs
(default, used in scheduled CI) or rewriting the public base URL to local disk files
(`--local-base catalog/`) for pre-publish testing.
"""

import argparse
import re
import sys
from pathlib import Path

import duckdb

PUBLIC_BASE = "https://data.source.coop/isaaccorley/210maps"
SQL_FENCE_RE = re.compile(r"```sql\s*\n(.*?)```", re.DOTALL)
CLAIM_RE = re.compile(r"<!--\s*claim-check:\s*(.*?)\s*-->", re.DOTALL)


def run_sql_block(con: duckdb.DuckDBPyConnection, sql: str) -> list[tuple]:
    # Strip INSTALL/LOAD lines because extensions are already loaded on the shared connection
    lines = [
        ln
        for ln in sql.splitlines()
        if not re.match(r"^\s*(INSTALL|LOAD)\s+(spatial|httpfs)\s*;?\s*$", ln, re.IGNORECASE)
    ]
    cleaned = "\n".join(lines).strip()
    if not cleaned:
        return []
    return con.execute(cleaned).fetchall()


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify documented DuckDB queries and claim checks.")
    parser.add_argument("--catalog-root", type=Path, default=Path("catalog"))
    parser.add_argument(
        "--local-base",
        type=Path,
        default=None,
        help="Rewrite published Source Coop URLs to this local directory for offline verification.",
    )
    parser.add_argument("--limit", type=int, default=0, help="Optional cap on Markdown files checked (0 = all).")
    args = parser.parse_args()

    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")
    con.execute("INSTALL httpfs; LOAD httpfs;")

    md_files = sorted(args.catalog_root.rglob("*.md"))
    if args.limit > 0:
        md_files = md_files[: args.limit]

    queries_run = 0
    claims_run = 0
    failures: list[str] = []

    for md_path in md_files:
        text = md_path.read_text()
        if args.local_base is not None:
            text = text.replace(PUBLIC_BASE, str(args.local_base.resolve()))

        for idx, match in enumerate(SQL_FENCE_RE.finditer(text), start=1):
            sql = match.group(1)
            if "read_parquet(" not in sql:
                continue
            queries_run += 1
            try:
                rows = run_sql_block(con, sql)
                if len(rows) == 0:
                    failures.append(f"{md_path}: SQL block #{idx} returned 0 rows")
            except Exception as exc:
                failures.append(f"{md_path}: SQL block #{idx} failed: {exc}")

        for idx, match in enumerate(CLAIM_RE.finditer(text), start=1):
            sql = match.group(1)
            claims_run += 1
            try:
                rows = run_sql_block(con, sql)
                if len(rows) > 0:
                    failures.append(f"{md_path}: claim-check #{idx} contradicted ({rows[:3]})")
            except Exception as exc:
                failures.append(f"{md_path}: claim-check #{idx} failed: {exc}")

    con.close()
    print(f"Checked {queries_run} SQL block(s) and {claims_run} claim check(s) across {len(md_files)} file(s).")
    if failures:
        for f in failures:
            print(f"FAIL: {f}", file=sys.stderr)
        return 1
    print("OK: all documented queries and claim checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
