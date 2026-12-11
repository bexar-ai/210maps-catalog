"""STAC v0.3.0 builders, style/thumbnail helpers, catalog link sync, and DuckDB profiler."""

import fcntl
import hashlib
import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import geopandas as gpd
import matplotlib
import matplotlib.pyplot as plt
import pyarrow.parquet as pq

matplotlib.use("Agg")

SCHEMA_PORTOLAN_V030 = "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"
SCHEMA_TABLE = "https://stac-extensions.github.io/table/v1.2.0/schema.json"
SCHEMA_FILE = "https://stac-extensions.github.io/file/v2.1.0/schema.json"
SCHEMA_PROJECTION = "https://stac-extensions.github.io/projection/v2.0.0/schema.json"
SCHEMA_WEB_MAP_LINKS = "https://stac-extensions.github.io/web-map-links/v1.3.0/schema.json"

BEXAR_BBOX = [-98.806, 29.114, -98.116, 29.761]
COSA_GIS_TERMS_URL = "https://opendata-cosagis.opendata.arcgis.com/"

# Distinct warm civic palette per subcatalog so sibling collections are visually varied.
SUBCATALOG_COLORS: dict[str, tuple[str, str]] = {
    "boundaries": ("#1B5E63", "#0E3C40"),
    "zoning-land-use": ("#B84A27", "#7A2F17"),
    "transportation": ("#2C5282", "#1A365D"),
    "infrastructure-utilities": ("#2F6F4E", "#1C4532"),
    "public-safety": ("#9B2C2C", "#63171B"),
    "city-services-permits": ("#B7791F", "#744210"),
    "economy-demographics": ("#553C9A", "#322659"),
    "public-health": ("#97266D", "#521B41"),
}

SUBCATALOG_PALETTES: dict[str, list[str]] = {
    "boundaries": ["#1B5E63", "#2A7B82", "#0F4C5C", "#3D8B8E", "#19647E"],
    "zoning-land-use": ["#B84A27", "#C8643B", "#9A3412", "#D97706", "#A44A3F"],
    "transportation": ["#2C5282", "#3182CE", "#2B6CB0", "#1E40AF", "#0369A1"],
    "infrastructure-utilities": ["#2F6F4E", "#388E3C", "#0F766E", "#4D7C0F", "#15803D"],
    "public-safety": ["#9B2C2C", "#C53030", "#B91C1C", "#DC2626", "#7F1D1D"],
    "city-services-permits": ["#B7791F", "#D69E2E", "#C05621", "#B45309", "#92400E"],
    "economy-demographics": ["#553C9A", "#6B46C1", "#4C51BF", "#7C3AED", "#4338CA"],
    "public-health": ["#97266D", "#B83280", "#831843", "#BE185D", "#9D174D"],
}


def utc_now_rfc3339() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(path)


def sha256_multihash(path: Path) -> str:
    """Return STAC file:checksum multihash (0x12=sha2-256, 0x20=32 bytes)."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def browser_url_for(rel_json_path: str, target_cfg: dict[str, str]) -> str:
    base = target_cfg["browser_url"].rstrip("/")
    rel = rel_json_path.lstrip("./")
    if not rel or rel == "catalog.json":
        return f"{base}/"
    # Hash-mode STAC browser route relative to root catalog
    return f"{base}/#/{rel}"


def build_navigation_links(rel_json_path: str, target_cfg: dict[str, str]) -> list[dict[str, str]]:
    return [
        {
            "rel": "alternate",
            "href": browser_url_for(rel_json_path, target_cfg),
            "type": "text/html",
            "title": "Open in 210maps data browser",
        },
        {
            "rel": "vcs",
            "href": target_cfg["vcs_url"],
            "type": "text/html",
            "title": "Source repository",
        },
        {
            "rel": "issues",
            "href": target_cfg["issues_url"],
            "type": "text/html",
            "title": "Issue tracker",
        },
        {
            "rel": "about",
            "href": target_cfg["hosting_url"],
            "type": "text/html",
            "title": "Source Cooperative hosting page",
        },
    ]


def full_extent_zoom(bbox: list[float], width: int = 1024, height: int = 768) -> int:
    west, south, east, north = bbox[0], bbox[1], bbox[2], bbox[3]
    span_x = max(east - west, 1e-6) / 360.0

    def merc(lat: float) -> float:
        lat = max(min(lat, 85.0511), -85.0511)
        return (1.0 - math.log(math.tan(math.radians(lat)) + 1.0 / math.cos(math.radians(lat))) / math.pi) / 2.0

    span_y = max(abs(merc(south) - merc(north)), 1e-6)
    fits = [width / (512.0 * span_x), height / (512.0 * span_y)]
    return max(0, min(14, math.floor(math.log2(min(fits)))))


def pick_collection_color(subcatalog: str, coll_id: str) -> tuple[str, str]:
    palette = SUBCATALOG_PALETTES.get(subcatalog, ["#1B5E63"])
    idx = int(hashlib.md5(coll_id.encode("utf-8")).hexdigest()[:8], 16) % len(palette)
    fill = palette[idx]
    _, stroke = SUBCATALOG_COLORS.get(subcatalog, ("#1B5E63", "#0E3C40"))
    return fill, stroke


def build_default_style(
    coll_id: str,
    title: str,
    subcatalog: str,
    geom_type: str,
    source_layer: str,
) -> dict[str, Any]:
    fill_color, stroke_color = pick_collection_color(subcatalog, coll_id)
    g = (geom_type or "").lower()
    layers: list[dict[str, Any]] = []
    if "polygon" in g:
        layers.append({
            "id": f"{coll_id}-fill",
            "type": "fill",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "fill-color": fill_color,
                "fill-opacity": 0.45,
            },
        })
        layers.append({
            "id": f"{coll_id}-outline",
            "type": "line",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "line-color": stroke_color,
                "line-width": 1.2,
                "line-opacity": 0.9,
            },
        })
    elif "line" in g:
        layers.append({
            "id": f"{coll_id}-line",
            "type": "line",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "line-color": fill_color,
                "line-width": ["interpolate", ["linear"], ["zoom"], 9, 1.0, 14, 2.5],
                "line-opacity": 0.85,
            },
        })
    else:
        layers.append({
            "id": f"{coll_id}-circle",
            "type": "circle",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "circle-color": fill_color,
                "circle-radius": ["interpolate", ["linear"], ["zoom"], 9, 2.5, 14, 5.5],
                "circle-stroke-color": "#FFFFFF",
                "circle-stroke-width": 0.8,
                "circle-opacity": 0.85,
            },
        })

    return {
        "version": 8,
        "name": f"{title} — Default",
        "sources": {
            "data": {
                "type": "vector",
                "url": f"pmtiles://../{coll_id}.pmtiles",
            }
        },
        "layers": layers,
    }


def render_baseline_thumbnail(
    gdf_wgs84: gpd.GeoDataFrame,
    out_path: Path,
    fill_color: str,
    stroke_color: str,
) -> None:
    """Render a 3:2 landscape JPEG thumbnail (900x600) in Web Mercator."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sample = gdf_wgs84
    if len(sample) > 50_000:
        sample = sample.sample(n=50_000, random_state=42)
    gdf_3857 = sample.to_crs("EPSG:3857")
    minx, miny, maxx, maxy = gdf_3857.total_bounds
    dx = max(maxx - minx, 500.0)
    dy = max(maxy - miny, 500.0)
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0

    # Enforce 3:2 aspect ratio with 8% margin
    target_aspect = 1.5
    if dx / dy > target_aspect:
        half_w = dx * 0.54
        half_h = half_w / target_aspect
    else:
        half_h = dy * 0.54
        half_w = half_h * target_aspect

    fig, ax = plt.subplots(figsize=(6.0, 4.0), dpi=150)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    ax.set_facecolor("#F6F4EF")
    ax.set_xlim(cx - half_w, cx + half_w)
    ax.set_ylim(cy - half_h, cy + half_h)

    gtypes = set(gdf_3857.geometry.geom_type.dropna().unique())
    if any("Polygon" in t for t in gtypes):
        gdf_3857.plot(
            ax=ax,
            facecolor=fill_color,
            edgecolor=stroke_color,
            alpha=0.55,
            linewidth=0.7,
            zorder=3,
        )
    elif any("Line" in t for t in gtypes):
        gdf_3857.plot(ax=ax, color=fill_color, linewidth=1.1, alpha=0.85, zorder=3)
    else:
        gdf_3857.plot(
            ax=ax,
            color=fill_color,
            edgecolor="#FFFFFF",
            linewidth=0.3,
            markersize=10 if len(gdf_3857) < 2000 else 3,
            alpha=0.85,
            zorder=3,
        )

    try:
        import contextily as ctx

        ctx.add_basemap(
            ax,
            source=ctx.providers.CartoDB.PositronNoLabels
            if False
            else "https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
            alpha=0.75,
            attribution="",
            zorder=1,
        )
    except Exception:
        pass

    ax.set_axis_off()
    fig.savefig(out_path, format="jpeg", dpi=150, pil_kwargs={"quality": 85})
    plt.close(fig)


def arrow_type_to_stac(dtype_str: str) -> str:
    s = dtype_str.lower()
    if "int" in s:
        return "integer"
    if "float" in s or "double" in s or "decimal" in s:
        return "double"
    if "bool" in s:
        return "boolean"
    if "timestamp" in s or "date" in s:
        return "datetime"
    if "binary" in s or "wkb" in s:
        return "byte_array"
    return "string"


def _json_safe(val: Any) -> Any:
    if val is None or isinstance(val, (bool, int, float, str)):
        if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
            return None
        return val
    return str(val)


def profile_parquet(
    parquet_path: Path,
    collection_id: str,
    subcatalog: str,
    is_spatial: bool,
    bbox_wgs84: list[float],
    crs_str: str | None,
    out_profile_path: Path,
    dropped_null_geoms: int = 0,
) -> dict[str, Any]:
    """Profile Parquet columns with DuckDB and write structured profile JSON."""
    con = duckdb.connect()
    if is_spatial:
        try:
            con.execute("LOAD spatial;")
        except Exception:
            con.execute("INSTALL spatial; LOAD spatial;")

    p_sql = str(parquet_path).replace("'", "''")
    row_count = int(con.execute(f"SELECT count(*) FROM read_parquet('{p_sql}')").fetchone()[0])
    desc_rows = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{p_sql}')").fetchall()

    columns_profile: list[dict[str, Any]] = []
    numeric_types = (
        "TINYINT",
        "SMALLINT",
        "INTEGER",
        "BIGINT",
        "HUGEINT",
        "UTINYINT",
        "USMALLINT",
        "UINTEGER",
        "UBIGINT",
        "FLOAT",
        "DOUBLE",
        "DECIMAL",
    )

    for col_name, col_type, *_ in desc_rows:
        qcol = '"' + col_name.replace('"', '""') + '"'
        ctype_upper = col_type.upper()
        if col_name in ("geometry", "bbox") or "GEOMETRY" in ctype_upper or "STRUCT" in ctype_upper:
            null_cnt = int(
                con.execute(
                    f"SELECT count(*) FILTER (WHERE {qcol} IS NULL) FROM read_parquet('{p_sql}')"
                ).fetchone()[0]
            )
            columns_profile.append({
                "name": col_name,
                "dtype": col_type,
                "null_count": null_cnt,
                "null_pct": round((null_cnt / row_count * 100.0), 2) if row_count else 0.0,
                "distinct_count": None,
                "top_20_values": [],
            })
            continue

        stats_row = con.execute(
            f"""
            SELECT
                count(*) FILTER (WHERE {qcol} IS NULL) AS null_cnt,
                approx_count_distinct({qcol}) AS approx_dist
            FROM read_parquet('{p_sql}')
            """
        ).fetchone()
        null_cnt = int(stats_row[0])
        distinct_cnt = int(stats_row[1])
        if row_count <= 200_000:
            distinct_cnt = int(
                con.execute(
                    f"SELECT count(DISTINCT {qcol}) FROM read_parquet('{p_sql}')"
                ).fetchone()[0]
            )

        top_rows = con.execute(
            f"""
            SELECT CAST({qcol} AS VARCHAR) AS val, count(*) AS cnt
            FROM read_parquet('{p_sql}')
            WHERE {qcol} IS NOT NULL
            GROUP BY 1
            ORDER BY 2 DESC, 1 ASC
            LIMIT 20
            """
        ).fetchall()
        top_20 = [{"value": _json_safe(r[0]), "count": int(r[1])} for r in top_rows]

        entry: dict[str, Any] = {
            "name": col_name,
            "dtype": col_type,
            "null_count": null_cnt,
            "null_pct": round((null_cnt / row_count * 100.0), 2) if row_count else 0.0,
            "distinct_count": distinct_cnt,
            "top_20_values": top_20,
        }

        if any(ctype_upper.startswith(nt) for nt in numeric_types):
            q_row = con.execute(
                f"""
                SELECT
                    min({qcol})::DOUBLE,
                    quantile_cont({qcol}, 0.25)::DOUBLE,
                    quantile_cont({qcol}, 0.50)::DOUBLE,
                    quantile_cont({qcol}, 0.75)::DOUBLE,
                    max({qcol})::DOUBLE
                FROM read_parquet('{p_sql}')
                WHERE {qcol} IS NOT NULL
                """
            ).fetchone()
            entry["numeric_stats"] = {
                "min": _json_safe(q_row[0]),
                "p25": _json_safe(q_row[1]),
                "median": _json_safe(q_row[2]),
                "p75": _json_safe(q_row[3]),
                "max": _json_safe(q_row[4]),
            }

        if any(tt in ctype_upper for tt in ("DATE", "TIMESTAMP")):
            t_row = con.execute(
                f"""
                SELECT min({qcol})::TIMESTAMP, max({qcol})::TIMESTAMP
                FROM read_parquet('{p_sql}')
                WHERE {qcol} IS NOT NULL
                """
            ).fetchone()
            if t_row and t_row[0] is not None and t_row[1] is not None:
                entry["temporal_range"] = {
                    "min": t_row[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "max": t_row[1].strftime("%Y-%m-%dT%H:%M:%SZ"),
                }

        columns_profile.append(entry)

    # Compute overall temporal interval across any native date/timestamp columns
    t_mins = [c["temporal_range"]["min"] for c in columns_profile if "temporal_range" in c]
    t_maxs = [c["temporal_range"]["max"] for c in columns_profile if "temporal_range" in c]
    temporal_interval = [min(t_mins), max(t_maxs)] if t_mins and t_maxs else [None, None]

    pf = pq.ParquetFile(parquet_path)
    profile = {
        "collection_id": collection_id,
        "subcatalog": subcatalog,
        "parquet_path": str(parquet_path),
        "file_size_bytes": parquet_path.stat().st_size,
        "row_count": row_count,
        "num_row_groups": pf.metadata.num_row_groups,
        "max_row_group_rows": max(
            (pf.metadata.row_group(i).num_rows for i in range(pf.metadata.num_row_groups)),
            default=0,
        ),
        "is_spatial": is_spatial,
        "crs": crs_str,
        "bbox_wgs84": bbox_wgs84,
        "temporal_interval": temporal_interval,
        "dropped_null_or_empty_geoms": dropped_null_geoms,
        "columns": columns_profile,
    }
    con.close()
    write_json_atomic(out_profile_path, profile)
    return profile


def sync_catalog_links(catalog_root: Path, plan: dict[str, Any]) -> None:
    """Safely synchronize subcatalog and root catalog.json child links + READMEs."""
    lock_path = catalog_root / ".sync.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("w") as lock_f:
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX)
        try:
            _sync_catalog_links_unlocked(catalog_root, plan)
        finally:
            fcntl.flock(lock_f.fileno(), fcntl.LOCK_UN)
    try:
        lock_path.unlink(missing_ok=True)
    except OSError:
        pass


def _sync_catalog_links_unlocked(catalog_root: Path, plan: dict[str, Any]) -> None:
    target_cfg = plan["target"]
    subcats_meta = plan["subcatalogs"]
    root_children: list[dict[str, str]] = []
    newest_updated: str | None = None

    for sub_id, meta in subcats_meta.items():
        sub_dir = catalog_root / sub_id
        if not sub_dir.is_dir():
            continue

        coll_links: list[dict[str, str]] = []
        sub_newest: str | None = None
        for coll_json_path in sorted(sub_dir.glob("*/collection.json")):
            coll = json.loads(coll_json_path.read_text())
            cid = coll_json_path.parent.name
            coll_links.append({
                "rel": "child",
                "href": f"./{cid}/collection.json",
                "type": "application/json",
                "title": coll.get("title") or cid,
            })
            u = coll.get("updated")
            if u and (sub_newest is None or u > sub_newest):
                sub_newest = u

        if not coll_links:
            continue

        if sub_newest and (newest_updated is None or sub_newest > newest_updated):
            newest_updated = sub_newest

        sub_cat = {
            "type": "Catalog",
            "stac_version": "1.1.0",
            "stac_extensions": [SCHEMA_PORTOLAN_V030],
            "id": sub_id,
            "title": meta["title"],
            "description": (
                f"{meta['description']} Browse collections in the "
                f"[210maps data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) "
                f"or consult [AGENTS.md](AGENTS.md) for DuckDB recipes and join keys."
            ),
            "links": [
                {"rel": "root", "href": "../catalog.json", "type": "application/json"},
                {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
                {
                    "rel": "describedby",
                    "href": "./README.md",
                    "type": "text/markdown",
                    "title": f"{meta['title']} README",
                },
                {
                    "rel": "agents",
                    "href": "./AGENTS.md",
                    "type": "text/markdown",
                    "title": f"{meta['title']} agent guide",
                },
                *build_navigation_links(f"{sub_id}/catalog.json", target_cfg),
                *coll_links,
            ],
        }
        if sub_newest:
            sub_cat["updated"] = sub_newest
        write_json_atomic(sub_dir / "catalog.json", sub_cat)

        # Write subcatalog README.md and AGENTS.md if missing or regenerate README TOC
        rows_md = []
        for cl in coll_links:
            cid = Path(cl["href"]).parent.name
            b_url = browser_url_for(f"{sub_id}/{cid}/collection.json", target_cfg)
            rows_md.append(f"| [{cl['title']}]({b_url}) | `{cid}` | [README]({cid}/README.md) · [AGENTS]({cid}/AGENTS.md) |")
        sub_readme = (
            f"# {meta['title']}\n\n"
            f"**[Open in data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) · "
            f"[Source repository]({target_cfg['vcs_url']}) · "
            f"[Report a problem]({target_cfg['issues_url']}) · "
            f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
            f"> For automated query recipes and CRS notes, see [AGENTS.md](AGENTS.md).\n\n"
            f"{meta['description']}\n\n"
            f"## Collections\n\n"
            f"| Collection | ID | Documentation |\n"
            f"| --- | --- | --- |\n"
            + "\n".join(rows_md)
            + "\n\n"
            "## License & Provenance\n\n"
            "Mirrored from City of San Antonio open data portals (`data.sanantonio.gov` and CoSA GIS ArcGIS Online). "
            "See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.\n"
        )
        (sub_dir / "README.md").write_text(sub_readme)

        agents_path = sub_dir / "AGENTS.md"
        if not agents_path.exists():
            sub_agents = (
                f"# AGENTS.md — {meta['title']}\n\n"
                f"Subcatalog under [210maps](../AGENTS.md) (`{target_cfg['public_base']}/{sub_id}/catalog.json`).\n\n"
                f"## Collections\n\n"
                + "\n".join(f"- `{Path(cl['href']).parent.name}` — {cl['title']}" for cl in coll_links)
                + "\n\nRead each collection's `AGENTS.md` for native CRS, join keys, and tested DuckDB queries.\n"
            )
            agents_path.write_text(sub_agents)

        root_children.append({
            "rel": "child",
            "href": f"./{sub_id}/catalog.json",
            "type": "application/json",
            "title": meta["title"],
        })

    # Update root catalog.json preserving non-child links
    root_path = catalog_root / "catalog.json"
    root_doc = json.loads(root_path.read_text())
    non_child_links = [lnk for lnk in root_doc.get("links", []) if lnk.get("rel") != "child"]
    root_doc["links"] = [*non_child_links, *root_children]
    if newest_updated:
        root_doc["updated"] = newest_updated
    write_json_atomic(root_path, root_doc)
