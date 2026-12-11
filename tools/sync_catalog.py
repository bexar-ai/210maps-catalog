#!/usr/bin/env python3
"""Synchronize all 8 thematic subcatalogs and root catalog.json + README TOCs deterministically.

Safe and idempotent: running twice produces zero diff. Run after batch ingestion
and enrichment finish.
"""

import argparse
import json
import os
import shutil
from pathlib import Path
from typing import Any

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_PLAN = WORK_DIR / "catalog_plan.json"
DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parent.parent / "catalog"
DEFAULT_LOGO = DEFAULT_CATALOG_ROOT / "_assets" / "logo.png"

SCHEMA_PORTOLAN_V030 = "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"

DEFAULT_TARGET: dict[str, str] = {
    "id": "210maps",
    "public_base": "https://data.source.coop/isaaccorley/210maps",
    "hosting_url": "https://source.coop/isaaccorley/210maps",
    "browser_url": "https://210maps.com/",
    "vcs_url": "https://github.com/isaaccorley/210maps-catalog",
    "issues_url": "https://github.com/isaaccorley/210maps-catalog/issues",
}

DEFAULT_SUBCATALOGS: dict[str, dict[str, str]] = {
    "boundaries": {
        "title": "Boundaries & Governance",
        "description": "Municipal limits, City Council districts, Bexar County boundaries, school districts, annexation history, and neighborhood boundaries for San Antonio, Texas.",
    },
    "zoning-land-use": {
        "title": "Zoning & Land Use",
        "description": "City of San Antonio zoning districts, future land use, SA Tomorrow sub-area plans, historic preservation districts, special overlays, parcels, and subdivision plats.",
    },
    "transportation": {
        "title": "Transportation & Mobility",
        "description": "Streets, sidewalks, VIA transit routes and stops, pavement condition, bicycle facilities, traffic counts, bridges, and downtown parking.",
    },
    "infrastructure-utilities": {
        "title": "Infrastructure, Parks & Sensors",
        "description": "Stormwater drainage networks, Infrastructure Management Program (IMP) projects, municipal bond projects, parks and trails, and SmartSA streetlight sensor data.",
    },
    "environment-agriculture": {
        "title": "Environment, Water & Agriculture",
        "description": "FEMA floodplains, Edwards Aquifer zones, creeks and watersheds, USDA soils and cropland, ecoregions, TxGIO bare-earth LiDAR elevation, and 60 cm NAIP aerial imagery for Bexar County, Texas.",
    },
    "public-safety": {
        "title": "Public Safety",
        "description": "San Antonio Police Department (SAPD), Bexar County Sheriff (BCSO), and San Antonio Fire Department (SAFD) service records, fire stations, response districts, and public safety facilities.",
    },
    "city-services-permits": {
        "title": "City Services & Permits",
        "description": "SA311 service requests, address points, Development Services building permits and plan reviews, Board of Adjustment cases, public libraries, schools, and animal shelter intake.",
    },
    "economy-demographics": {
        "title": "Economy & Demographics",
        "description": "Census tract equity indicators, Tax Increment Reinvestment Zones (TIRZ), Opportunity Zones, economic development incentives, employment, income, food access, and business metrics.",
    },
    "public-health": {
        "title": "Public Health",
        "description": "San Antonio Metropolitan Health District and Bexar County COVID-19 surveillance, lab testing, vaccinations, mortality archives, and public health timelines.",
    },
}


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(path)


def browser_url_for(rel_json_path: str, target_cfg: dict[str, str]) -> str:
    base = target_cfg["browser_url"].rstrip("/")
    rel = rel_json_path.lstrip("./")
    if not rel or rel == "catalog.json":
        return f"{base}/"
    return f"{base}/#/{rel}"


def nav_links(rel_json_path: str, target_cfg: dict[str, str]) -> list[dict[str, str]]:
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


def is_cog_collection(coll: dict[str, Any]) -> bool:
    for a in (coll.get("assets") or {}).values():
        atype = (a.get("type") or "").lower()
        href = (a.get("href") or "").lower()
        if "geotiff" in atype or href.endswith((".tif", ".tiff")):
            return True
    return False


def sync_all(catalog_root: Path, plan: dict[str, Any] | None = None, logo_src: Path | None = None) -> dict[str, Any]:
    target_cfg = dict(DEFAULT_TARGET)
    if plan and isinstance(plan.get("target"), dict):
        target_cfg.update(plan["target"])
    subcats_meta: dict[str, dict[str, str]] = dict(DEFAULT_SUBCATALOGS)
    if plan and isinstance(plan.get("subcatalogs"), dict):
        for k, v in plan["subcatalogs"].items():
            subcats_meta.setdefault(k, v)
    public_base = target_cfg["public_base"].rstrip("/")

    # Copy PNG logo if present
    logo_dest = catalog_root / "_assets" / "logo.png"
    if logo_src and logo_src.exists():
        logo_dest.parent.mkdir(parents=True, exist_ok=True)
        if logo_src.resolve() != logo_dest.resolve():
            shutil.copy2(logo_src, logo_dest)

    root_children: list[dict[str, str]] = []
    subcat_toc_rows: list[str] = []
    newest_updated: str | None = None
    total_collections = 0
    total_spatial = 0
    total_raster = 0
    total_tabular = 0

    for sub_id, meta in subcats_meta.items():
        sub_dir = catalog_root / sub_id
        if not sub_dir.is_dir():
            continue

        coll_links: list[dict[str, str]] = []
        coll_toc_rows: list[str] = []
        sub_newest: str | None = None
        sub_spatial = 0
        sub_raster = 0
        sub_tabular = 0

        for coll_json_path in sorted(sub_dir.glob("*/collection.json")):
            coll = json.loads(coll_json_path.read_text())
            cid = coll_json_path.parent.name
            title = coll.get("title") or cid
            is_cog = is_cog_collection(coll)
            is_spatial = is_cog or any(lnk.get("rel") == "pmtiles" for lnk in coll.get("links", [])) or (
                "geoparquet:feature_count" in coll
            )
            if is_cog:
                sub_raster += 1
                sub_spatial += 1
            elif is_spatial:
                sub_spatial += 1
            else:
                sub_tabular += 1

            row_cnt = coll.get("table:row_count")
            cnt_str = f"{row_cnt:,}" if isinstance(row_cnt, int) else "—"
            kind_str = (
                "Cloud-Optimized GeoTIFF (COG)"
                if is_cog
                else ("GeoParquet + PMTiles" if is_spatial else "Parquet (Tabular)")
            )
            b_url = browser_url_for(f"{sub_id}/{cid}/collection.json", target_cfg)
            coll_toc_rows.append(
                f"| [{title}]({b_url}) | `{cid}` | {kind_str} | {cnt_str} | [README]({cid}/README.md) · [AGENTS]({cid}/AGENTS.md) |"
            )

            coll_links.append({
                "rel": "child",
                "href": f"./{cid}/collection.json",
                "type": "application/json",
                "title": title,
            })
            u = coll.get("updated")
            if u and (sub_newest is None or u > sub_newest):
                sub_newest = u

        if not coll_links:
            continue

        total_collections += len(coll_links)
        total_spatial += sub_spatial
        total_raster += sub_raster
        total_tabular += sub_tabular
        if sub_newest and (newest_updated is None or sub_newest > newest_updated):
            newest_updated = sub_newest

        sub_cat: dict[str, Any] = {
            "type": "Catalog",
            "stac_version": "1.1.0",
            "stac_extensions": [SCHEMA_PORTOLAN_V030],
            "id": sub_id,
            "title": meta["title"],
            "description": (
                f"{meta['description']} Browse collections in the "
                f"[210maps data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) "
                f"or read [AGENTS.md](AGENTS.md) for DuckDB query conventions."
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
                *nav_links(f"{sub_id}/catalog.json", target_cfg),
                *coll_links,
            ],
        }
        if sub_newest:
            sub_cat["updated"] = sub_newest
        write_json_atomic(sub_dir / "catalog.json", sub_cat)

        sub_readme = (
            f"# {meta['title']}\n\n"
            f"**[Open in data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) · "
            f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
            f"> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS rules and DuckDB access patterns.\n\n"
            f"{meta['description']}\n\n"
            f"## Collections\n\n"
            f"| Collection | ID | Format | Rows | Documentation |\n"
            f"| --- | --- | --- | ---: | --- |\n"
            + "\n".join(coll_toc_rows)
            + "\n\n"
            "## License & Provenance\n\n"
            "Mirrored from City of San Antonio open data portals (`data.sanantonio.gov` and CoSA GIS ArcGIS Online). "
            "See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.\n"
        )
        (sub_dir / "README.md").write_text(sub_readme)

        sub_agents = (
            f"# AGENTS.md — {meta['title']}\n\n"
            f"- **STAC Subcatalog:** `{public_base}/{sub_id}/catalog.json`\n"
            f"- **Parent Catalog:** `../AGENTS.md`\n\n"
            f"## Collections\n\n"
            + "\n".join(
                f"- `{Path(cl['href']).parent.name}` — {cl['title']} (`{public_base}/{sub_id}/{Path(cl['href']).parent.name}/collection.json`)"
                for cl in coll_links
            )
            + "\n\nRead each collection's `AGENTS.md` for CRS unit rules, decoded domain tables, join keys, and tested DuckDB queries.\n"
        )
        (sub_dir / "AGENTS.md").write_text(sub_agents)

        root_children.append({
            "rel": "child",
            "href": f"./{sub_id}/catalog.json",
            "type": "application/json",
            "title": meta["title"],
        })
        count_breakdown = (
            f"{len(coll_links)} ({sub_spatial - sub_raster} vector, {sub_raster} raster, {sub_tabular} tabular)"
            if sub_raster
            else f"{len(coll_links)} ({sub_spatial} spatial, {sub_tabular} tabular)"
        )
        subcat_toc_rows.append(
            f"| [{meta['title']}]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) | `{sub_id}` | {count_breakdown} | {meta['description']} | [README]({sub_id}/README.md) |"
        )

    # Rebuild root catalog.json cleanly
    root_links: list[dict[str, str]] = [
        {
            "rel": "self",
            "href": f"{public_base}/catalog.json",
            "type": "application/json",
        },
        {"rel": "root", "href": "./catalog.json", "type": "application/json"},
        {
            "rel": "describedby",
            "href": "./README.md",
            "type": "text/markdown",
            "title": "Catalog README",
        },
        {
            "rel": "agents",
            "href": "./AGENTS.md",
            "type": "text/markdown",
            "title": "Catalog agent guide",
        },
    ]
    if logo_dest.exists():
        root_links.append({
            "rel": "icon",
            "href": "./_assets/logo.png",
            "type": "image/png",
            "title": "210maps — San Antonio Open Data logo",
        })
    root_links.extend(nav_links("catalog.json", target_cfg))
    root_links.extend(root_children)

    root_doc: dict[str, Any] = {
        "type": "Catalog",
        "stac_version": "1.1.0",
        "stac_extensions": [SCHEMA_PORTOLAN_V030],
        "id": target_cfg["id"],
        "title": "210maps — San Antonio Open Data",
        "description": (
            "Cloud-native geospatial and civic open data mirror for the City of San Antonio and Bexar County, Texas. "
            "Converts open datasets from [data.sanantonio.gov](https://data.sanantonio.gov/) and the "
            "[CoSA GIS Open Data Hub](https://opendata-cosagis.opendata.arcgis.com/) into spatially sorted GeoParquet, "
            "PMTiles vector tiles, and ZSTD Parquet tables hosted on [Source Cooperative](https://source.coop/isaaccorley/210maps). "
            f"Browse and download collections in the [210maps data browser]({target_cfg['browser_url']}), "
            "or read [AGENTS.md](AGENTS.md) for DuckDB queries, coordinate system notes, and cross-collection join keys."
        ),
        "links": root_links,
    }
    if newest_updated:
        root_doc["updated"] = newest_updated
    write_json_atomic(catalog_root / "catalog.json", root_doc)

    # Rebuild root catalog README.md TOC
    root_readme = (
        "# 210maps — San Antonio Open Data\n\n"
        f"**[Open in data browser]({target_cfg['browser_url']}) · "
        f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
        "> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for DuckDB access patterns, "
        "CRS unit conversions (`EPSG:2278` US survey feet vs `EPSG:4326`), and cross-collection join keys.\n\n"
        "Cloud-native [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data mirror for the "
        "City of San Antonio and Bexar County, Texas. Datasets are republished from "
        "[Open Data SA](https://data.sanantonio.gov/), the [CoSA GIS Open Data Hub](https://opendata-cosagis.opendata.arcgis.com/), "
        "the [CoSA COVID-19 Data Hub](https://cosacovid-cosagis.hub.arcgis.com/), and public county, state, and federal sources "
        "into Hilbert-sorted GeoParquet 1.1, PMTiles vector tiles, Cloud-Optimized GeoTIFFs, and ZSTD Parquet tables hosted on "
        "[Source Cooperative](https://source.coop/isaaccorley/210maps).\n\n"
        "## Thematic Subcatalogs\n\n"
        "| Subcatalog | ID | Collections | Scope | Docs |\n"
        "| --- | --- | --- | --- | --- |\n"
        + "\n".join(subcat_toc_rows)
        + "\n\n"
        "## Quick Start (DuckDB)\n\n"
        "```sql\n"
        "INSTALL spatial; LOAD spatial;\n"
        "INSTALL httpfs; LOAD httpfs;\n\n"
        "SELECT District, Name, SqMiles\n"
        f"FROM read_parquet('{public_base}/boundaries/council-districts/council-districts.parquet')\n"
        "ORDER BY District;\n"
        "```\n\n"
        "## License, Provenance & Upstream Quirks\n\n"
        "This repository hosts an independent cloud-native mirror of public datasets for San Antonio and Bexar County, Texas, "
        "and is not an official City of San Antonio or Bexar County portal. "
        "Native Open Data SA CKAN datasets carry [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (`CC-BY-4.0`); "
        "CoSA GIS layers are distributed \"as is\" under the [City of San Antonio Privacy Policy and Disclaimer](https://www.sa.gov/Disclaimer); "
        "state and federal collections retain their respective upstream public licenses. "
        "Every collection links directly to its authoritative upstream source via `rel: via`.\n\n"
        "For verifiable upstream portal bugs, mixed-CRS CSV defects, S3 redirect traps, and SAPD/SAFD coding caveats documented during mirroring, see [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md).\n"
    )
    (catalog_root / "README.md").write_text(root_readme)

    root_agents = (
        "# AGENTS.md — 210maps San Antonio Open Data Catalog\n\n"
        "## Overview & Entrypoint\n\n"
        f"- **STAC Root:** `{public_base}/catalog.json`\n"
        f"- **Data Browser:** `{target_cfg['browser_url']}`\n"
        f"- **Hosting Repository:** `{target_cfg['hosting_url']}`\n"
        "- **Spec:** Portolan `v0.3.0` / STAC `1.1.0`\n\n"
        "Crawl `catalog.json` -> thematic subcatalog `catalog.json` -> leaf `collection.json`. "
        "Select assets by `roles` (`data`, `visual`, `style`, `default`, `thumbnail`, `source`), never by asset key.\n\n"
        "## Coordinate Reference Systems\n\n"
        "- Most City of San Antonio GIS vector layers preserve their native projected CRS: **`EPSG:2278`** "
        "(NAD83 / Texas South Central, **US survey feet**) or **`EPSG:6588`** (NAD83(2011) / Texas South Central, **US survey feet**).\n"
        "- `ST_Area(geometry)` and `ST_Length(geometry)` on `EPSG:2278` / `EPSG:6588` return **square feet** and **feet** "
        "(divide by `27,878,400` for square miles or `43,560` for acres; divide length by `5,280` for miles).\n"
        "- PMTiles archives are always reprojected to Web Mercator / WGS84 for browser rendering.\n"
        "- Always check a collection's `AGENTS.md` and `DESCRIBE` output before mixing CRS in spatial joins; "
        "transform with `ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', always_xy := true)` when needed.\n\n"
        "## Cross-Collection Join Keys\n\n"
        "- **City Council Districts (`1`–`10`):** Join `boundaries/council-districts` (`District`) with "
        "`public-safety/safd-calls-for-service` (`council_district`), "
        "`public-safety/safd-arson-investigations` (`council_district`), "
        "`city-services-permits/board-of-adjustments`, and `city-services-permits/service-calls-311`.\n"
        "- **ZIP Codes (5-digit Texas ZIPs `782xx`):** Join `public-health/covid-19-cases-by-zip-code` or ZIP boundaries with "
        "`public-safety/sapd-calls-for-service` (`Postal_Code`), `public-safety/sapd-offenses` (`Zip_Code`), "
        "`public-safety/sapd-arrests` (`Zip_Code`), `public-safety/safd-inspections` (`zip_code`), "
        "and `economy-demographics/business-by-zip-code` (`ZipCode`).\n"
        "- **Census Tracts:** Join `economy-demographics/census-tracts-equity-variables` with "
        "`economy-demographics/capital-data` and `economy-demographics/access-to-capital`.\n\n"
        "## Access Pattern (DuckDB)\n\n"
        "```sql\n"
        "INSTALL spatial; LOAD spatial;\n"
        "INSTALL httpfs; LOAD httpfs;\n\n"
        "-- Remote bbox-pruned query against Source Cooperative\n"
        "SELECT *\n"
        f"FROM read_parquet('{public_base}/boundaries/council-districts/council-districts.parquet')\n"
        "LIMIT 10;\n"
        "```\n\n"
        "## Notes on Provenance\n\n"
        "All data in this catalog is mirrored from City of San Antonio public endpoints (`data.sanantonio.gov` and "
        "`services.arcgis.com/g1fRTDLeMgspWrYp`). Check `updated` in each `collection.json` for the latest sync timestamp "
        "and follow `rel: via` for the authoritative upstream source.\n\n"
        "## Upstream Data Bugs & Quirks\n\n"
        "See [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md) for verified upstream City of San Antonio portal bugs "
        "(mixed `EPSG:2278`/`EPSG:4326` CSV rows, `EPSG:3857`-in-`CRS84` COVID coordinates, dummy `(0,0)` layers, "
        "CKAN S3 `:443` SigV4 redirects, stale sizes, and SAPD/SAFD sentinel codes) and how 210maps normalizes them.\n"
    )
    (catalog_root / "AGENTS.md").write_text(root_agents)

    return {
        "subcatalogs": len(root_children),
        "collections": total_collections,
        "spatial": total_spatial,
        "raster": total_raster,
        "tabular": total_tabular,
        "logo_present": logo_dest.exists(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Synchronize 210maps subcatalog and root STAC files.")
    parser.add_argument("--plan", type=Path, default=None, help="Optional catalog_plan.json override.")
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG_ROOT)
    parser.add_argument("--logo", type=Path, default=DEFAULT_LOGO)
    args = parser.parse_args()

    plan = json.loads(args.plan.read_text()) if args.plan and args.plan.exists() else None
    stats = sync_all(args.catalog_root, plan, args.logo)
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
