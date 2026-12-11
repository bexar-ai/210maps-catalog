#!/usr/bin/env python3
"""Build a STAC Gazetteer v1.0.0 cloud-native search index for San Antonio & Bexar County (210maps).

Produces a byte-wise UTF-8 sorted Parquet file (`bexar-gazetteer.parquet`) with
small row groups (4,096 rows) for fast browser HTTP Range binary search via
hyparquet, plus a STAC 1.1.0 Collection conforming to:
  https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json

Run:
  uv run --python 3.13 tools/build_gazetteer.py
"""

import hashlib
import json
import re
import struct
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
CATALOG_ROOT = ROOT / "catalog"
SUBCATALOG = "boundaries"
COLLECTION_ID = "bexar-gazetteer"
COLLECTION_DIR = CATALOG_ROOT / SUBCATALOG / COLLECTION_ID
PARQUET_PATH = COLLECTION_DIR / f"{COLLECTION_ID}.parquet"
CURATED_PLACES_PATH = Path("/Users/isaaccorley/github/210maps/public/data/sa_places.json")

ROW_GROUP_ROWS = 4096
BEXAR_BBOX = [-98.81, 29.11, -98.12, 29.76]

WHITESPACE_RE = re.compile(r"\s+")
CITY_ZIP_SUFFIX_RE = re.compile(
    r",?\s+(SAN ANTONIO|HELOTES|CONVERSE|UNIVERSAL CITY|LIVE OAK|SCHERTZ|SELMA|LEON VALLEY|"
    r"ALAMO HEIGHTS|TERRELL HILLS|OLMOS PARK|CASTLE HILLS|SHAVANO PARK|WINDCREST|KIRBY|"
    r"BALCONES HEIGHTS|HOLLYWOOD PARK|HILL COUNTRY VILLAGE|FAIR OAKS RANCH|SOMERSET|LYTLE|"
    r"VON ORMY|ELMENDORF|ST HEDWIG|CHINA GROVE|GREY FOREST|SANDY OAKS|ADKINS|ATASCOSA|"
    r"MACDONA|BOERNE|CIBOLO|BULVERDE|NEW BRAUNFELS|LA VERNIA|FLORESVILLE),?\s+TX(?:\s+\d{5})?$",
    re.IGNORECASE,
)

UPPER_TOKENS = {
    "TX", "US", "FM", "SH", "IH", "LP", "PR", "CR", "ISD", "CISD",
    "N", "S", "E", "W", "NE", "NW", "SE", "SW", "II", "III", "IV",
    "UTSA", "UTHSCSA", "SAPD", "SAFD", "VIA", "JBSA", "AFB", "ESD",
    "HEB", "AT&T", "BEXAR", "COSA", "MLK",
}


def normalize_gazetteer_name(text: str) -> str:
    """Exact stac-gazetteer nfd-strip-marks-lower/1 normalization."""
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in nfd if not unicodedata.category(ch).startswith("M"))
    lowered = stripped.lower()
    cleaned = "".join(
        ch if (ch.isalnum() or ch in (" ", "'", "-")) else " "
        for ch in lowered
    )
    return WHITESPACE_RE.sub(" ", cleaned).strip()


def smart_title(text: str) -> str:
    """Convert ALL-CAPS civic/address text to clean Title Case preserving acronyms."""
    s = WHITESPACE_RE.sub(" ", (text or "").strip())
    if not s:
        return ""
    if any(ch.islower() for ch in s):
        return s
    parts: list[str] = []
    for tok in s.split(" "):
        clean_tok = tok.strip(",.")
        if clean_tok.upper() in UPPER_TOKENS:
            parts.append(tok.upper())
        elif re.match(r"^\d+(ST|ND|RD|TH)$", clean_tok, re.IGNORECASE):
            parts.append(tok.lower())
        elif "'" in tok:
            sub = tok.split("'")
            parts.append("'".join(p.capitalize() if p else "" for p in sub))
        else:
            parts.append(tok.capitalize())
    return " ".join(parts)


def valid_bbox(xmin: Any, ymin: Any, xmax: Any, ymax: Any) -> tuple[float, float, float, float] | None:
    try:
        x0, y0, x1, y1 = float(xmin), float(ymin), float(xmax), float(ymax)
    except (TypeError, ValueError):
        return None
    if not (-99.3 <= x0 <= x1 <= -97.8 and 28.8 <= y0 <= y1 <= 30.1):
        return None
    return (round(x0, 6), round(y0, 6), round(x1, 6), round(y1, 6))


def sha256_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return "1220" + h.hexdigest()


def read_parquet_footer_metadata_bytes(path: Path) -> int:
    with path.open("rb") as f:
        f.seek(-8, 2)
        tail = f.read(8)
    if tail[4:] != b"PAR1":
        raise ValueError(f"{path} does not end with PAR1 magic")
    thrift_len = struct.unpack("<I", tail[:4])[0]
    return int(thrift_len) + 8


def bbox_2278_sql(expr: str = "geometry") -> str:
    """SQL snippet to transform EPSG:2278 geometry to WGS84 bbox coordinates."""
    return (
        f"ST_XMin(ST_Transform({expr}, 'EPSG:2278', 'EPSG:4326', true)), "
        f"ST_YMin(ST_Transform({expr}, 'EPSG:2278', 'EPSG:4326', true)), "
        f"ST_XMax(ST_Transform({expr}, 'EPSG:2278', 'EPSG:4326', true)), "
        f"ST_YMax(ST_Transform({expr}, 'EPSG:2278', 'EPSG:4326', true))"
    )


def collect_rows() -> list[dict[str, Any]]:
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")

    rows: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, int, str]] = set()
    seen_addr_norm: set[str] = set()

    def add_row(
        *,
        name: str,
        level: int,
        feature_id: str,
        source: str,
        bbox: tuple[float, float, float, float] | None,
        parent_name: str | None = None,
        feature_class: str = "place",
        alt_of: str | None = None,
        dedupe_addr: bool = False,
    ) -> None:
        clean_name = WHITESPACE_RE.sub(" ", (name or "").strip())
        if not clean_name or bbox is None:
            return
        name_norm = normalize_gazetteer_name(clean_name)
        if len(name_norm) < 2:
            return
        parent = WHITESPACE_RE.sub(" ", (parent_name or "").strip()) or None
        if dedupe_addr:
            if name_norm in seen_addr_norm:
                return
            seen_addr_norm.add(name_norm)
        key = (name_norm, level, (parent or "").lower())
        if key in seen_keys:
            return
        seen_keys.add(key)
        rows.append({
            "name": clean_name,
            "name_norm": name_norm,
            "level": int(level),
            "feature_id": str(feature_id),
            "bbox": {
                "xmin": float(bbox[0]),
                "ymin": float(bbox[1]),
                "xmax": float(bbox[2]),
                "ymax": float(bbox[3]),
            },
            "country": "US",
            "parent_name": parent,
            "source": source,
            "class": feature_class,
            "alt_of": alt_of,
        })

    # 1. Level 0-1: Curated local places (neighborhoods, districts, ZIPs, parks, cities)
    if CURATED_PLACES_PATH.exists():
        for idx_i, pl in enumerate(json.loads(CURATED_PLACES_PATH.read_text())):
            b = pl.get("b")
            c = pl.get("c")
            if b and len(b) == 4:
                bb = valid_bbox(b[0], b[1], b[2], b[3])
            elif c and len(c) == 2:
                bb = valid_bbox(c[0], c[1], c[0], c[1])
            else:
                bb = None
            k = str(pl.get("k") or "place")
            lvl = 0 if k in ("city",) else (1 if k in ("zip", "district", "neighborhood", "school", "historic") else 2)
            add_row(
                name=str(pl.get("n") or ""),
                level=lvl,
                feature_id=str(pl.get("id") or f"curated-{idx_i}"),
                source="sa-places",
                bbox=bb,
                parent_name=str(pl.get("sub") or "San Antonio, TX"),
                feature_class=k,
            )

    # 2. Level 1: Council Districts, School Districts, ZIPs, Neighborhoods, Historic Districts, Recorded Plats
    p = CATALOG_ROOT / "boundaries/council-districts/council-districts.parquet"
    for dist, nm, bbox in con.execute(f"SELECT District, Name, bbox FROM read_parquet('{p}')").fetchall():
        if dist is None or not bbox:
            continue
        add_row(
            name=f"City Council District {dist}",
            level=1,
            feature_id=f"cd-{dist}",
            source="council-districts",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=f"San Antonio · {nm}" if nm else "San Antonio, TX",
            feature_class="district",
        )

    p = CATALOG_ROOT / "boundaries/bexar-county-school-districts/bexar-county-school-districts.parquet"
    for oid, nm, bbox in con.execute(f"SELECT OBJECTID, SDName, bbox FROM read_parquet('{p}') WHERE SDName IS NOT NULL").fetchall():
        add_row(
            name=str(nm).strip(),
            level=1,
            feature_id=f"isd-{oid}",
            source="bexar-county-school-districts",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name="Bexar County, TX",
            feature_class="school_district",
        )

    p = CATALOG_ROOT / "boundaries/bexar-zip-codes/bexar-zip-codes.parquet"
    for z, po, x0, y0, x1, y1 in con.execute(
        f"SELECT ZIP, PO_NAME, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE ZIP IS NOT NULL AND geometry IS NOT NULL"
    ).fetchall():
        z_str = str(z).strip()[:5]
        po_str = smart_title(str(po or "San Antonio"))
        bb = valid_bbox(x0, y0, x1, y1)
        add_row(
            name=f"ZIP {z_str}",
            level=1,
            feature_id=f"zip-{z_str}",
            source="bexar-zip-codes",
            bbox=bb,
            parent_name=f"{po_str}, TX",
            feature_class="zip",
        )
        add_row(
            name=z_str,
            level=1,
            feature_id=f"zip-{z_str}-num",
            source="bexar-zip-codes",
            bbox=bb,
            parent_name=f"{po_str}, TX",
            feature_class="zip",
            alt_of=f"zip-{z_str}",
        )

    p = CATALOG_ROOT / "boundaries/neighborhood-associations/neighborhood-associations.parquet"
    for oid, nm, x0, y0, x1, y1 in con.execute(
        f"SELECT OBJECTID, Name, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE Name IS NOT NULL AND geometry IS NOT NULL"
    ).fetchall():
        add_row(
            name=str(nm).strip(),
            level=1,
            feature_id=f"na-{oid}",
            source="neighborhood-associations",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="San Antonio, TX",
            feature_class="neighborhood",
        )

    p = CATALOG_ROOT / "zoning-land-use/historic-districts/historic-districts.parquet"
    for oid, nm, x0, y0, x1, y1 in con.execute(
        f"SELECT OBJECTID, NAME, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE NAME IS NOT NULL AND geometry IS NOT NULL"
    ).fetchall():
        add_row(
            name=f"{str(nm).strip()} Historic District",
            level=1,
            feature_id=f"hd-{oid}",
            source="historic-districts",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="San Antonio, TX",
            feature_class="historic",
        )

    p = CATALOG_ROOT / "zoning-land-use/recorded-plats/recorded-plats.parquet"
    for nm, x0, y0, x1, y1 in con.execute(f"""
        SELECT
            trim(PlatName),
            min(ST_XMin(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))),
            min(ST_YMin(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))),
            max(ST_XMax(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))),
            max(ST_YMax(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true)))
        FROM read_parquet('{p}')
        WHERE PlatName IS NOT NULL AND length(trim(PlatName)) >= 3 AND geometry IS NOT NULL
        GROUP BY trim(PlatName)
    """).fetchall():
        add_row(
            name=smart_title(str(nm)),
            level=1,
            feature_id=f"plat-{normalize_gazetteer_name(str(nm))[:40]}",
            source="recorded-plats",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="Subdivision · Bexar County",
            feature_class="subdivision",
        )

    # 3. Level 2: Civic POIs (City Hall, Parks, Libraries, Schools, Fire Stations, Landmarks)
    p = CATALOG_ROOT / "boundaries/city-hall/city-hall.parquet"
    for oid, nm, x0, y0, x1, y1 in con.execute(
        f"SELECT OBJECTID, Name, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE geometry IS NOT NULL"
    ).fetchall():
        add_row(
            name="San Antonio City Hall",
            level=2,
            feature_id=f"city-hall-{oid}",
            source="city-hall",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="100 Military Plaza · San Antonio, TX",
            feature_class="civic",
        )

    p = CATALOG_ROOT / "infrastructure-utilities/park-boundaries/park-boundaries.parquet"
    for pid, nm, x0, y0, x1, y1 in con.execute(
        f"SELECT ParkID, ParkName, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE ParkName IS NOT NULL AND geometry IS NOT NULL"
    ).fetchall():
        add_row(
            name=str(nm).strip(),
            level=2,
            feature_id=f"park-{pid}",
            source="park-boundaries",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="San Antonio, TX",
            feature_class="park",
        )

    p = CATALOG_ROOT / "city-services-permits/library-branches/library-branches.parquet"
    for lid, nm, x0, y0, x1, y1 in con.execute(
        f"SELECT LibraryID, LibraryName, {bbox_2278_sql()} FROM read_parquet('{p}') WHERE LibraryName IS NOT NULL AND geometry IS NOT NULL"
    ).fetchall():
        add_row(
            name=str(nm).strip(),
            level=2,
            feature_id=f"lib-{lid}",
            source="library-branches",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="San Antonio Public Library",
            feature_class="civic",
        )

    p = CATALOG_ROOT / "city-services-permits/tea-public-schools/tea-public-schools.parquet"
    for oid, nm, dist, bbox in con.execute(
        f"SELECT ObjectID, USER_School_Name, USER_District_Name, bbox FROM read_parquet('{p}') WHERE USER_School_Name IS NOT NULL AND bbox IS NOT NULL"
    ).fetchall():
        add_row(
            name=smart_title(str(nm)),
            level=2,
            feature_id=f"school-{oid}",
            source="tea-public-schools",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=smart_title(str(dist or "Bexar County")),
            feature_class="school",
        )

    p = CATALOG_ROOT / "public-safety/public-safety-facilities/public-safety-facilities.parquet"
    for oid, nm, addr, bbox in con.execute(
        f"SELECT OBJECTID, Name, Address, bbox FROM read_parquet('{p}') WHERE Name IS NOT NULL AND bbox IS NOT NULL"
    ).fetchall():
        add_row(
            name=smart_title(str(nm)),
            level=2,
            feature_id=f"psf-{oid}",
            source="public-safety-facilities",
            bbox=valid_bbox(bbox["xmin"], bbox["ymin"], bbox["xmax"], bbox["ymax"]),
            parent_name=smart_title(str(addr or "San Antonio, TX")),
            feature_class="civic",
        )

    p = CATALOG_ROOT / "zoning-land-use/historic-landmark-sites/historic-landmark-sites.parquet"
    for oid, nm, stnum, stname, x0, y0, x1, y1 in con.execute(
        f"SELECT OBJECTID, CommonName, StreetNumber, StreetName, {bbox_2278_sql()} FROM read_parquet('{p}') "
        "WHERE CommonName IS NOT NULL AND trim(CommonName) <> '' AND lower(trim(CommonName)) <> 'individual landmark' AND geometry IS NOT NULL"
    ).fetchall():
        parent_addr = " ".join(x for x in (str(stnum or "").strip(), str(stname or "").strip()) if x)
        add_row(
            name=str(nm).strip(),
            level=2,
            feature_id=f"hlm-{oid}",
            source="historic-landmark-sites",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name=parent_addr or "San Antonio, TX",
            feature_class="historic",
        )

    # 4. Level 2: Aggregated street names from official CoSA/Bexar addresses
    p_addr = CATALOG_ROOT / "city-services-permits/addresses/addresses.parquet"
    street_rows = con.execute(f"""
        WITH pts AS (
            SELECT
                trim(concat_ws(' ',
                    nullif(trim(PreDirection), ''),
                    nullif(trim(Name), ''),
                    nullif(trim(AbbrevType), ''),
                    nullif(trim(PostDirection), '')
                )) AS street_name,
                ST_X(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true)) AS lon,
                ST_Y(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true)) AS lat
            FROM read_parquet('{p_addr}')
            WHERE ExpiredDate IS NULL AND Name IS NOT NULL AND trim(Name) <> '' AND geometry IS NOT NULL
        )
        SELECT street_name, min(lon), min(lat), max(lon), max(lat)
        FROM pts
        WHERE length(street_name) >= 3
        GROUP BY street_name
    """).fetchall()
    for idx_i, (st, x0, y0, x1, y1) in enumerate(street_rows):
        add_row(
            name=f"{smart_title(str(st))}, San Antonio",
            level=2,
            feature_id=f"street-{idx_i}",
            source="addresses",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="Bexar County, TX",
            feature_class="street",
        )

    # 5. Level 3: Authoritative City of San Antonio / Bexar Address Points (623k active addresses)
    addr_rows = con.execute(f"""
        SELECT
            any_value(trim(Address)) AS addr,
            any_value(AddrKey) AS akey,
            min(ST_X(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))) AS x0,
            min(ST_Y(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))) AS y0,
            max(ST_X(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))) AS x1,
            max(ST_Y(ST_Transform(geometry, 'EPSG:2278', 'EPSG:4326', true))) AS y1
        FROM read_parquet('{p_addr}')
        WHERE ExpiredDate IS NULL AND Address IS NOT NULL AND trim(Address) <> '' AND geometry IS NOT NULL
        GROUP BY upper(trim(Address))
    """).fetchall()

    seen_street_prefix: set[str] = set()
    for addr, akey, x0, y0, x1, y1 in addr_rows:
        addr_title = smart_title(str(addr))
        street_norm = normalize_gazetteer_name(addr_title)
        seen_street_prefix.add(street_norm)
        add_row(
            name=f"{addr_title}, San Antonio, TX",
            level=3,
            feature_id=f"addr-{akey}",
            source="addresses",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name="San Antonio, TX",
            feature_class="address",
            dedupe_addr=True,
        )

    # 6. Level 3 supplement: Unique suburban/countywide BCAD parcel situs addresses not in CoSA addresses
    p_parcels = CATALOG_ROOT / "zoning-land-use/txgio-bexar-parcels/txgio-bexar-parcels.parquet"
    parcel_rows = con.execute(f"""
        SELECT
            any_value(trim(SITUS_ADDR)) AS addr,
            any_value(nullif(trim(situs_zip), '')) AS zip,
            any_value(PROP_ID) AS pid,
            min(bbox.xmin), min(bbox.ymin), max(bbox.xmax), max(bbox.ymax)
        FROM read_parquet('{p_parcels}')
        WHERE SITUS_ADDR IS NOT NULL AND trim(SITUS_ADDR) <> ''
          AND regexp_matches(trim(SITUS_ADDR), '^[0-9]+\\s+[A-Za-z]')
          AND bbox IS NOT NULL
        GROUP BY upper(trim(SITUS_ADDR))
    """).fetchall()
    for raw_addr, zipcode, pid, x0, y0, x1, y1 in parcel_rows:
        raw_s = WHITESPACE_RE.sub(" ", str(raw_addr).strip())
        street_only = CITY_ZIP_SUFFIX_RE.sub("", raw_s).strip(" ,")
        street_norm = normalize_gazetteer_name(street_only)
        if not street_norm or street_norm in seen_street_prefix:
            continue
        seen_street_prefix.add(street_norm)
        display = smart_title(raw_s)
        z = str(zipcode).strip()[:5] if zipcode else ""
        parent = f"Bexar County, TX {z}" if z else "Bexar County, TX"
        add_row(
            name=display,
            level=3,
            feature_id=f"bcad-{pid}",
            source="txgio-bexar-parcels",
            bbox=valid_bbox(x0, y0, x1, y1),
            parent_name=parent,
            feature_class="address",
            dedupe_addr=True,
        )

    rows.sort(key=lambda r: (r["name_norm"].encode("utf-8"), r["level"], r["name"].encode("utf-8")))
    return rows


def write_gazetteer(rows: list[dict[str, Any]]) -> dict[str, Any]:
    COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    # Verify strict non-decreasing UTF-8 byte order
    prev = b""
    for idx_i, r in enumerate(rows):
        cur = r["name_norm"].encode("utf-8")
        if cur < prev:
            raise AssertionError(f"Sort order violation at row {idx_i}: {cur!r} < {prev!r}")
        prev = cur

    bbox_type = pa.struct([
        pa.field("xmin", pa.float32(), nullable=False),
        pa.field("ymin", pa.float32(), nullable=False),
        pa.field("xmax", pa.float32(), nullable=False),
        pa.field("ymax", pa.float32(), nullable=False),
    ])
    schema = pa.schema([
        pa.field("name", pa.string(), nullable=False),
        pa.field("name_norm", pa.string(), nullable=False),
        pa.field("level", pa.int32(), nullable=False),
        pa.field("feature_id", pa.string(), nullable=False),
        pa.field("bbox", bbox_type, nullable=False),
        pa.field("country", pa.string(), nullable=False),
        pa.field("parent_name", pa.string(), nullable=True),
        pa.field("source", pa.string(), nullable=False),
        pa.field("class", pa.string(), nullable=False),
        pa.field("alt_of", pa.string(), nullable=True),
    ])

    table = pa.Table.from_pydict(
        {
            "name": [r["name"] for r in rows],
            "name_norm": [r["name_norm"] for r in rows],
            "level": [r["level"] for r in rows],
            "feature_id": [r["feature_id"] for r in rows],
            "bbox": [r["bbox"] for r in rows],
            "country": [r["country"] for r in rows],
            "parent_name": [r["parent_name"] for r in rows],
            "source": [r["source"] for r in rows],
            "class": [r["class"] for r in rows],
            "alt_of": [r["alt_of"] for r in rows],
        },
        schema=schema,
    )

    pq.write_table(
        table,
        PARQUET_PATH,
        compression="zstd",
        compression_level=3,
        row_group_size=ROW_GROUP_ROWS,
        use_dictionary=["level", "country", "parent_name", "source", "class"],
        write_statistics=["name_norm"],
        write_page_index=False,
    )

    pf = pq.ParquetFile(PARQUET_PATH)
    num_rgs = pf.metadata.num_row_groups
    file_size = PARQUET_PATH.stat().st_size
    footer_bytes = read_parquet_footer_metadata_bytes(PARQUET_PATH)
    checksum = sha256_multihash(PARQUET_PATH)

    prev_min = b""
    for rg_i in range(num_rgs):
        col_meta = pf.metadata.row_group(rg_i).column(1)
        stats = col_meta.statistics
        if stats is None or not stats.has_min_max:
            raise AssertionError(f"Row group {rg_i} missing name_norm min/max statistics")
        rg_min = str(stats.min).encode("utf-8")
        if rg_min < prev_min:
            raise AssertionError(f"Row group {rg_i} min {rg_min!r} < prev {prev_min!r}")
        prev_min = rg_min

    levels = sorted({r["level"] for r in rows})
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    table_columns = [
        {"name": "name", "type": "string", "description": "Display name or formatted street address."},
        {"name": "name_norm", "type": "string", "description": "Normalized sort key (nfd-strip-marks-lower/1), sorted byte-wise UTF-8 ascending."},
        {"name": "level", "type": "int32", "description": "Gazetteer hierarchy level: 0=municipality, 1=district/ZIP/neighborhood/subdivision, 2=street/civic POI, 3=street address."},
        {"name": "feature_id", "type": "string", "description": "Stable feature identifier from the source layer."},
        {"name": "bbox", "type": "struct", "description": "WGS84 (EPSG:4326) bounding box struct {xmin, ymin, xmax, ymax} as float32."},
        {"name": "country", "type": "string", "description": "ISO country code (US)."},
        {"name": "parent_name", "type": "string", "description": "Parent city, ZIP, or county context for dropdown display."},
        {"name": "source", "type": "string", "description": "Catalog collection ID supplying this gazetteer row."},
        {"name": "class", "type": "string", "description": "Feature class (address, street, city, district, neighborhood, subdivision, school, park, zip, historic, civic)."},
        {"name": "alt_of", "type": "string", "description": "Primary feature_id when this row is an alternate name alias."},
    ]

    collection = {
        "type": "Collection",
        "stac_version": "1.1.0",
        "stac_extensions": [
            "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json",
            "https://stac-extensions.github.io/table/v1.2.0/schema.json",
            "https://stac-extensions.github.io/file/v2.1.0/schema.json",
            "https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json",
        ],
        "id": COLLECTION_ID,
        "title": "San Antonio & Bexar County Cloud-Native Gazetteer & Address Index",
        "description": (
            "STAC Gazetteer v1.0.0 searchable index of San Antonio and Bexar County street addresses, "
            "street names, subdivisions, neighborhoods, council districts, ZIP codes, schools, parks, "
            "libraries, and historic landmarks compiled from official City of San Antonio address points "
            "and Bexar County Appraisal District parcels. Sorted byte-wise UTF-8 on `name_norm` in "
            "4,096-row groups for zero-server browser prefix search over plain HTTP Range requests."
        ),
        "license": "CC0-1.0",
        "keywords": [
            "gazetteer",
            "geocoding",
            "addresses",
            "San Antonio",
            "Bexar County",
            "stac-gazetteer",
        ],
        "providers": [
            {
                "name": "City of San Antonio & Bexar County Appraisal District",
                "roles": ["producer"],
                "url": "https://data.sanantonio.gov/",
            },
            {
                "name": "Isaac Corley",
                "roles": ["host"],
                "url": "https://isaac.earth",
            },
        ],
        "extent": {
            "spatial": {"bbox": [BEXAR_BBOX]},
            "temporal": {"interval": [[now_iso, now_iso]]},
        },
        "updated": now_iso,
        "gazetteer:levels": levels,
        "gazetteer:normalization": "nfd-strip-marks-lower/1",
        "gazetteer:sort": ["name_norm", "level"],
        "table:row_count": len(rows),
        "table:columns": table_columns,
        "assets": {
            "data": {
                "href": f"./{COLLECTION_ID}.parquet",
                "type": "application/vnd.apache.parquet",
                "title": "San Antonio & Bexar County sorted gazetteer index (Parquet)",
                "roles": ["data", "gazetteer-index"],
                "file:size": file_size,
                "file:checksum": checksum,
                "table:row_count": len(rows),
                "table:columns": table_columns,
                "gazetteer:feature_id_column": "feature_id",
                "gazetteer:row_groups": num_rgs,
                "gazetteer:row_group_rows": ROW_GROUP_ROWS,
                "gazetteer:footer_metadata_bytes": footer_bytes,
            }
        },
        "links": [
            {"rel": "root", "href": "../../catalog.json", "type": "application/json"},
            {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
            {"rel": "describedby", "href": "./README.md", "type": "text/markdown", "title": "Collection documentation"},
            {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown", "title": "Agent query guide"},
            {"rel": "via", "href": "https://data.sanantonio.gov/", "type": "text/html", "title": "City of San Antonio Open Data"},
            {"rel": "vcs", "href": "https://github.com/isaaccorley/210maps-catalog", "type": "text/html", "title": "Source repository"},
            {"rel": "issues", "href": "https://github.com/isaaccorley/210maps-catalog/issues", "type": "text/html", "title": "Issue tracker"},
            {"rel": "about", "href": "https://source.coop/isaaccorley/210maps", "type": "text/html", "title": "Source Cooperative hosting page"},
            {"rel": "alternate", "href": f"https://210maps.com/#/{SUBCATALOG}/{COLLECTION_ID}/collection.json", "type": "text/html", "title": "Open in 210maps"},
        ],
    }

    (COLLECTION_DIR / "collection.json").write_text(json.dumps(collection, indent=2, ensure_ascii=False) + "\n")

    readme = f"""# San Antonio & Bexar County Cloud-Native Gazetteer & Address Index

**[Open in data browser](https://210maps.com/#/{SUBCATALOG}/{COLLECTION_ID}/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

Cloud-native [STAC Gazetteer v1.0.0](https://cholmes.github.io/stac-gazetteer/gazetteer/v1.0.0/schema.json) index covering **{len(rows):,}** addresses, streets, subdivisions, neighborhoods, districts, ZIP codes, schools, parks, libraries, and historic landmarks across San Antonio and Bexar County, Texas.

## Index Layout

- **File:** `{COLLECTION_ID}.parquet` ({file_size / 1e6:.2f} MB, ZSTD)
- **Sort:** `name_norm` (byte-wise UTF-8 ascending, `nfd-strip-marks-lower/1`), `level`
- **Row groups:** {num_rgs} row groups of {ROW_GROUP_ROWS:,} rows (avg ~{file_size / max(num_rgs, 1) / 1024:.0f} KB/group)
- **Parquet footer metadata:** {footer_bytes:,} bytes

## Quick Start (DuckDB)

```sql
SELECT name, class, parent_name, bbox
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/{SUBCATALOG}/{COLLECTION_ID}/{COLLECTION_ID}.parquet')
WHERE name_norm >= '300 alamo' AND name_norm < '300 alamo~'
LIMIT 10;
```
"""
    (COLLECTION_DIR / "README.md").write_text(readme)

    agents_md = f"""# {COLLECTION_ID} — Agent Query Guide

- **Parquet URL:** `https://data.source.coop/isaaccorley/210maps/{SUBCATALOG}/{COLLECTION_ID}/{COLLECTION_ID}.parquet`
- **Collection URL:** `https://data.source.coop/isaaccorley/210maps/{SUBCATALOG}/{COLLECTION_ID}/collection.json`
- **Rows:** {len(rows):,} ({num_rgs} row groups × {ROW_GROUP_ROWS} rows)
- **Sort guarantee:** Strictly ascending byte-wise UTF-8 on `name_norm` (`nfd-strip-marks-lower/1`). Use prefix range predicates `name_norm >= '<prefix>' AND name_norm < '<prefix>~'` so row-group min/max pruning reads a single row group.
- **Coordinates:** `bbox` struct (`xmin`, `ymin`, `xmax`, `ymax`) in WGS84 (`EPSG:4326`).
"""
    (COLLECTION_DIR / "AGENTS.md").write_text(agents_md)

    return {
        "rows": len(rows),
        "file_size_mb": round(file_size / 1e6, 2),
        "row_groups": num_rgs,
        "avg_rg_kb": round(file_size / max(num_rgs, 1) / 1024, 1),
        "footer_bytes": footer_bytes,
    }


def main() -> None:
    rows = collect_rows()
    stats = write_gazetteer(rows)
    print(f"Built {COLLECTION_ID}: {json.dumps(stats)}")


if __name__ == "__main__":
    main()
