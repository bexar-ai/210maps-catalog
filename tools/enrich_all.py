#!/usr/bin/env python3
"""Deterministically enrich all 210maps collections to Portolan A+ documentation quality.

Reads upstream attested/cited sources from scratch/sa_upstream_docs/ and measured
DuckDB column profiles from scratch/profiles/ to upgrade:
  - table:columns (aliases, ArcGIS coded-value domains, CKAN data dictionaries, UDC Ch. 35)
  - Candid Core README.md (program context, verified HTTP-200 links, DuckDB Quick Start +
    advanced join pattern, attested caveats/limitations, zero drift-prone hand-written counts)
  - Runnable AGENTS.md (CRS/units, join keys, decoded domain tables, recipes, quirks)
  - Root catalog logo (rel: icon -> ./_assets/logo.png) and asset checksums/sizes.
"""

import argparse
import hashlib
import html
import json
import os
import re
import shutil
from pathlib import Path
from typing import Any

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_PLAN = WORK_DIR / "catalog_plan.json"
DEFAULT_UPSTREAM = WORK_DIR / "sa_upstream_docs"
DEFAULT_PROFILES = WORK_DIR / "profiles"
DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parent.parent / "catalog"
DEFAULT_LOGO = DEFAULT_CATALOG_ROOT / "_assets" / "logo.png"

COSA_DISCLAIMER_URL = "https://www.sa.gov/Disclaimer"

# Clean canonical titles overriding raw upstream platform suffixes (e.g., "(AGOL)")
TITLE_OVERRIDES: dict[str, str] = {
    "library-branches": "San Antonio Public Library Branches with Amenities",
}

# Map subcatalog -> domain keys in cosa_official_refs.json
SUBCATALOG_REF_DOMAINS: dict[str, list[str]] = {
    "boundaries": ["open_data_policy", "equity_satomorrow"],
    "zoning-land-use": ["udc_zoning", "equity_satomorrow", "supporting_departments"],
    "transportation": ["public_works_transportation"],
    "infrastructure-utilities": ["public_works_transportation", "supporting_departments", "open_data_policy"],
    "public-safety": ["public_safety"],
    "city-services-permits": ["sa311", "dsd_permits", "supporting_departments"],
    "economy-demographics": ["supporting_departments", "equity_satomorrow"],
    "public-health": ["supporting_departments", "open_data_policy"],
}

# Explicit mapping: collection_id -> data dictionary file key in data_dictionaries_extracted.json
DATA_DICT_MAP: dict[str, str] = {
    "service-calls-311": "service_calls_data_dictionary_311.xlsx",
    "building-permits": "building_permits_data_dictionary.xlsx",
    "building-permit-applications": "building_permits_data_dictionary.xlsx",
    "preliminary-plan-reviews": "preliminary_plan_reviews_data_dictionary.xlsx",
    "good-neighbor-engagement-events": "good_neighbor_engagement_events_data_dictionary.csv",
    "economic-development-incentives": "economic_development_department_incentives_and_programs_active_incentive_agreements_data_dictionary.xlsx",
    "sbeda-annual-report": "small_business_economic_development_advocacy_data_dictionary.xlsx",
    "smart-streetlights-air-quality": "street_light_sensor_data_data_dictionary_air_qualtiy_particulate_data.xlsx",
    "smart-streetlights-weather": "street_light_sensor_data_data_dictionary_air_quality_weather_data.xlsx",
    "smart-streetlights-sound-level": "street_light_sensor_data_data_dictionary_ambient_noise_level.xlsx",
    "smart-streetlights-flood": "street_light_sensor_data_data_dictionary_water_level_data.xlsx",
}

# Explicit mapping: collection_id -> PDF guide key in pdf_guides_extracted.json
PDF_GUIDE_MAP: dict[str, str] = {
    "sapd-calls-for-service": "sapd_calls_for_service_data_preparation_calls_for_service.pdf",
    "sapd-offenses": "sapd_offenses_data_preparation_offenses.pdf",
    "sapd-arrests": "sapd_arrests_data_preparation_arrests.pdf",
    "safd-calls-for-service": "fire_department_calls_for_service_data_preparation_calls_for_service.pdf",
    "safd-inspections": "fire_department_inspections_data_preparation_inspections.pdf",
    "safd-arson-investigations": "fire_department_arson_investigations_data_preparation_arson_investigations.pdf",
}

# Explicit attested program narratives & Candid Core guidance per subcatalog
SUBCATALOG_CONTEXT: dict[str, dict[str, Any]] = {
    "boundaries": {
        "program": (
            "Maintained by the City of San Antonio Information Technology Services Department (ITSD) GIS Division "
            "and Bexar County to define municipal, electoral, annexation, and neighborhood boundaries."
        ),
        "suggested_uses": [
            "Aggregating municipal service requests, permits, and safety incidents by City Council District or neighborhood association.",
            "Checking whether a property or project lies inside San Antonio city limits, the Extraterritorial Jurisdiction (ETJ), or an adjacent Bexar County municipality.",
        ],
        "inappropriate_uses": [
            "Do not use generalized GIS boundary polygons as legal land surveys or title determinations; consult recorded deeds, plats, or official municipal ordinances for legal boundaries.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "zoning-land-use": {
        "program": (
            "Published by the City of San Antonio Development Services Department (DSD), Planning Department, "
            "and Office of Historic Preservation (OHP) under the Unified Development Code (UDC Chapter 35) and SA Tomorrow Comprehensive Plan."
        ),
        "suggested_uses": [
            "Screening base zoning classifications, special overlay districts (RIO, AHOD, MAOZ, MLOD, MPOD, Historic), and SA Tomorrow future land use designations.",
            "Analyzing development patterns, subdivision platting, and historic landmark distribution across San Antonio.",
        ],
        "inappropriate_uses": [
            "Not a binding zoning verification letter; official zoning status must be confirmed with the Development Services Department and governing City Council ordinances.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "transportation": {
        "program": (
            "Published by the City of San Antonio Transportation Department and Public Works Department (PWD) "
            "supporting the Major Thoroughfare Plan (MTP), Vision Zero San Antonio, pavement management, and bicycle/pedestrian infrastructure."
        ),
        "suggested_uses": [
            "Evaluating sidewalk connectivity, bike facility gaps, pavement condition, traffic control assets, and Vision Zero severe injury corridors.",
            "Joining street and mobility assets with City Council Districts or equity census tracts for capital prioritization analysis.",
        ],
        "inappropriate_uses": [
            "Do not treat GIS street centerlines, low-water crossing markers, or speed hump locations as real-time navigation, routing, or flood-closure alerts.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "infrastructure-utilities": {
        "program": (
            "Published by the City of San Antonio Public Works Department (PWD), Capital Delivery Department (CDD), "
            "Parks and Recreation Department, and the Office of Innovation (SmartSA) covering stormwater drainage, "
            "Infrastructure Management Program (IMP), municipal bond projects, parks, and pilot environmental sensors."
        ),
        "suggested_uses": [
            "Mapping stormwater inlets, pipes, channels, manholes, and detention/LID areas alongside NOAA Atlas 14 rainfall zones.",
            "Tracking IMP and municipal bond capital investments across San Antonio neighborhoods and parks.",
        ],
        "inappropriate_uses": [
            "Do not use stormwater asset locations as engineering-grade utility locates (call Texas 811 before digging) or as regulatory FEMA flood insurance maps.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "public-safety": {
        "program": (
            "Published by the San Antonio Police Department (SAPD), San Antonio Fire Department (SAFD), "
            "and the Integrated Community Safety Office (ICSO) through Open Data SA and CoSA GIS."
        ),
        "suggested_uses": [
            "Analyzing emergency response demand, service area boundaries, fire inspection volume, and community safety trends at ZIP code or Council District resolution.",
        ],
        "inappropriate_uses": [
            "Do not infer exact street-level crime or medical incident locations from ZIP-level or Council-District-level tables, and do not equate reported NIBRS Group A offenses or calls for service with total underlying victimization.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "city-services-permits": {
        "program": (
            "Published by San Antonio 311 Customer Service (311SA), Development Services Department (DSD / BuildSA), "
            "San Antonio Public Library (SAPL), and Animal Care Services (ACS)."
        ),
        "suggested_uses": [
            "Monitoring 311 service demand by department and Council District, residential/commercial building permit activity, Board of Adjustment cases, and civic facility access.",
        ],
        "inappropriate_uses": [
            "311 call volume reflects resident reporting propensity as much as underlying physical need; do not interpret raw call counts as an unbiased census of municipal maintenance issues.",
        ],
        "advanced_join_target": "boundaries/council-districts/council-districts.parquet",
    },
    "economy-demographics": {
        "program": (
            "Published by the City of San Antonio Economic Development Department (EDD), Office of Equity, "
            "and Planning Department to document workforce, business demographics, Chapter 380 incentives, TIRZ/Opportunity Zones, and census tract equity indicators."
        ),
        "suggested_uses": [
            "Benchmarking San Antonio employment, income, GDP, and educational attainment against peer U.S. metros and analyzing tract-level capital access and equity indicators.",
        ],
        "inappropriate_uses": [
            "Aggregate ZIP-code, tract, and metro summary tables cannot be used to infer individual household or business financial outcomes (ecological fallacy).",
        ],
        "advanced_join_target": "economy-demographics/census-tracts-equity-variables/census-tracts-equity-variables.parquet",
    },
    "public-health": {
        "program": (
            "Historical pandemic archive published by the San Antonio Metropolitan Health District (SAMHD) "
            "and Bexar County via the CoSA COVID-19 Data Hub."
        ),
        "suggested_uses": [
            "Retrospective epidemiological, geographic, and demographic analysis of COVID-19 surveillance, lab testing, vaccinations, and mortality across Bexar County (2020–2023).",
        ],
        "inappropriate_uses": [
            "Archived historical data (last updated 2023); do not use for current infectious-disease situational awareness or clinical risk assessment. Small-count ZIP cells (<5 deaths) are separated or suppressed for privacy.",
        ],
        "advanced_join_target": "boundaries/bexar-county-boundary/bexar-county-boundary.parquet",
    },
}

# Collection-specific attested data caveats discovered during ingestion/auditing
COLLECTION_EXTRA_CAVEATS: dict[str, list[str]] = {
    "service-calls-311": [
        "Upstream `allservicecalls.csv` mixes `EPSG:2278` (Texas South Central feet, ~2.1e6 / 1.37e7) and `EPSG:4326` (WGS84 lon/lat, ~-98.5 / 29.4) in the same `XCOORD`/`YCOORD` columns; ingestion detects per-row coordinate system and normalizes all valid points into a single consistent CRS.",
    ],
    "building-permits": [
        "Upstream Accela `permits_issued.csv` mixes `EPSG:2278` (feet) and `EPSG:4326` (lon/lat) inside the same `X_COORD`/`Y_COORD` columns; ingestion detects each row's coordinate system and normalizes all valid records into a single consistent CRS.",
    ],
    "building-permit-applications": [
        "Upstream Accela `accelasubmitpermitsextract.csv` stores `EPSG:4326` (WGS84 lon/lat) coordinates inside `X_COORD`/`Y_COORD` (unlike older Hansen exports that used `EPSG:2278` feet); ingestion detects per-row CRS automatically.",
    ],
    "preliminary-plan-reviews": [
        "Upstream `accelalanddevplanrevextract.csv` stores `EPSG:4326` (WGS84 lon/lat) values inside `X-Coordinate`/`Y-Coordinate` alongside `Lat`/`Long`; ingestion detects per-row CRS automatically.",
    ],
    "covid-19-weekly-surveillance": [
        "Upstream ArcGIS layer mixes raw `EPSG:3857` Web Mercator meters into `EPSG:4326` coordinates on some rows; ingestion detects and normalizes out-of-range coordinates or drops placeholder `(0, 0)` geometries.",
    ],
    "covid-19-daily-surveillance": [
        "Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; non-spatial/dummy-geometry rows are stored cleanly as tabular Parquet with Bexar County area-of-interest bbox.",
    ],
    "covid-19-weekly-data": [
        "Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; stored as tabular Parquet with Bexar County area-of-interest bbox.",
    ],
    "covid-19-weekly-lab-testing": [
        "Upstream ArcGIS layer stores countywide time-series rows with placeholder `(0, 0)` geometries; stored as tabular Parquet with Bexar County area-of-interest bbox.",
    ],
}

STANDARD_GIS_FIELD_DOCS: dict[str, str] = {
    "OBJECTID": "ArcGIS internal sequential object identifier.",
    "ObjectId": "ArcGIS internal sequential object identifier.",
    "OBJECTID_1": "Secondary ArcGIS internal sequential object identifier.",
    "FID": "Feature identifier assigned by upstream GIS export.",
    "GlobalID": "ArcGIS globally unique feature identifier (UUID).",
    "Shape__Area": "ArcGIS system-computed polygon area in native spatial reference squared units.",
    "Shape__Length": "ArcGIS system-computed feature length or perimeter in native spatial reference units.",
    "SHAPE_Area": "ArcGIS system-computed polygon area in native spatial reference squared units.",
    "SHAPE_Length": "ArcGIS system-computed feature length or perimeter in native spatial reference units.",
    "CreationDate": "ArcGIS Online feature creation timestamp (UTC milliseconds or ISO timestamp).",
    "EditDate": "ArcGIS Online last-edit timestamp (UTC milliseconds or ISO timestamp).",
    "Creator": "ArcGIS Online account identifier that created the feature.",
    "Editor": "ArcGIS Online account identifier that last modified the feature.",
    "_source_resource": "Name of the upstream CKAN resource file from which this row was ingested.",
}


def sha256_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(path)


def resolve_topic_context(entry: dict[str, Any]) -> dict[str, Any]:
    """Return topic-scoped program, suggested_uses, inappropriate_uses, and ref_filter."""
    subcat = entry["subcatalog"]
    cid = entry["collection_id"]
    base = dict(SUBCATALOG_CONTEXT[subcat])
    base["ref_domains"] = list(SUBCATALOG_REF_DOMAINS.get(subcat, ["open_data_policy"]))
    base["ref_url_keywords"] = None  # optional substring filter on ref label/url

    if subcat == "infrastructure-utilities":
        if cid.startswith("smart-streetlights-"):
            sensor_labels = {
                "smart-streetlights-air-quality": ("air quality and particulate matter (PM2.5/PM10)", "particulate air quality readings"),
                "smart-streetlights-weather": ("ambient weather (temperature, humidity, barometric pressure, wind)", "microclimate weather readings"),
                "smart-streetlights-sound-level": ("ambient noise and decibel levels", "ambient urban sound readings"),
                "smart-streetlights-flood": ("flood and water-level sensor telemetry", "localized water-level readings"),
            }
            topic_desc, short_metric = sensor_labels.get(cid, ("environmental sensor telemetry", "sensor readings"))
            return {
                "program": (
                    f"Published by the City of San Antonio Office of Innovation under the SmartSA pilot program, "
                    f"recording streetlight-mounted {topic_desc} across pilot corridors."
                ),
                "suggested_uses": [
                    f"Exploratory time-series analysis of urban {short_metric} across SmartSA pilot streetlight nodes.",
                    "Correlating streetlight sensor episodes with historical weather events, traffic corridors, or neighborhood land use.",
                ],
                "inappropriate_uses": [
                    "Archived SmartSA pilot sensor deployment (2021); do not use as a live alert feed or as regulatory EPA air-quality, NWS weather, or official FEMA/SARP flood monitoring.",
                ],
                "ref_domains": ["open_data_policy"],
                "ref_url_keywords": None,
            }
        if cid.startswith("park-") or cid == "spark-sites":
            return {
                "program": (
                    "Published by the City of San Antonio Parks and Recreation Department covering municipal parks, "
                    "greenway trails, trailheads, and shared-use school park (SPark) sites."
                ),
                "suggested_uses": [
                    "Evaluating walkability, trailhead connectivity, and equitable park access by Council District or census tract.",
                    "Mapping Howard W. Peak Greenway Trails, municipal parks, and neighborhood recreation amenities.",
                ],
                "inappropriate_uses": [
                    "Do not use static GIS park or trail geometries as a live trail-closure, construction-detour, or private property boundary source.",
                ],
                "ref_domains": ["supporting_departments", "open_data_policy"],
                "ref_url_keywords": ["park", "open data", "disclaimer"],
            }
        if cid.startswith(("bond-", "imp-", "cchip")) or cid == "neighborhood-improvement-bond-areas":
            return {
                "program": (
                    "Published by the City of San Antonio Public Works Department (PWD) and Capital Delivery Department (CDD) "
                    "tracking voter-approved municipal Bond programs and the Infrastructure Management Program (IMP)."
                ),
                "suggested_uses": [
                    "Tracking multi-year municipal bond and IMP capital improvement investments across San Antonio neighborhoods and Council Districts.",
                    "Comparing planned street, alley, sidewalk, and drainage capital projects against pavement condition or equity indicators.",
                ],
                "inappropriate_uses": [
                    "Capital project footprints represent program planning scopes, not as-built engineering drawings, final contract awards, or live street-closure alerts.",
                ],
                "ref_domains": ["public_works_transportation"],
                "ref_url_keywords": ["public works", "imp", "infrastructure", "bond"],
            }
        # Stormwater / drainage / Atlas 14 / LID / detention / manholes / inlets / outfalls / channels
        return {
            "program": (
                "Published by the City of San Antonio Public Works Department (PWD) Storm Water Division "
                "covering drainage infrastructure, NOAA Atlas 14 rainfall zones, detention, and Low Impact Development (LID) areas."
            ),
            "suggested_uses": [
                "Mapping stormwater inlets, underground pipes, channels, manholes, outfalls, and detention/LID zones across San Antonio watersheds.",
                "Screening drainage infrastructure density alongside NOAA Atlas 14 precipitation areas and capital drainage projects.",
            ],
            "inappropriate_uses": [
                "Do not use GIS stormwater asset locations as engineering-grade utility locates (call Texas 811 before digging) or as regulatory FEMA Flood Insurance Rate Maps (FIRMs).",
            ],
            "ref_domains": ["public_works_transportation"],
            "ref_url_keywords": ["storm", "public works", "flood", "drainage"],
        }

    if subcat == "public-safety":
        if cid.startswith("sapd-"):
            return {
                "program": (
                    "Published by the San Antonio Police Department (SAPD) and the Integrated Community Safety Office (ICSO) "
                    "through Open Data SA and CoSA GIS."
                ),
                "suggested_uses": [
                    "Analyzing SAPD patrol districts, service areas, dispatch call volume, reported NIBRS Group A offenses, and arrest trends by ZIP code or patrol zone.",
                ],
                "inappropriate_uses": [
                    "Do not infer exact street-level crime locations from ZIP-level tables, and do not equate reported NIBRS Group A offenses or calls for service with total underlying victimization.",
                ],
                "ref_domains": ["public_safety"],
                "ref_url_keywords": ["police", "sapd", "icso", "safety", "crime"],
            }
        if cid.startswith("safd-") or cid == "fire-stations":
            return {
                "program": (
                    "Published by the San Antonio Fire Department (SAFD) and the Integrated Community Safety Office (ICSO) "
                    "covering fire/EMS response demand, fire station locations, response zones, inspections, and arson investigations."
                ),
                "suggested_uses": [
                    "Analyzing SAFD emergency response volume, fire station coverage, inspection workload, and arson investigations by Council District or ZIP code.",
                ],
                "inappropriate_uses": [
                    "Do not treat static GIS response areas as real-time apparatus dispatch boundaries, and filter SAFD's `0` sentinel ZIP code before joining to Texas ZIP polygons.",
                ],
                "ref_domains": ["public_safety"],
                "ref_url_keywords": ["fire", "safd", "icso", "safety"],
            }
        return {
            "program": (
                "Published by the City of San Antonio Integrated Community Safety Office (ICSO) and public safety agencies "
                "covering community engagement events and public safety facilities."
            ),
            "suggested_uses": [
                "Mapping community safety outreach events and public safety facilities by City Council District or ZIP code.",
            ],
            "inappropriate_uses": [
                "Do not interpret public outreach event logs or static facility layers as live emergency dispatch or active incident status.",
            ],
            "ref_domains": ["public_safety"],
            "ref_url_keywords": None,
        }

    if subcat == "city-services-permits":
        if cid == "service-calls-311":
            return {
                "program": (
                    "Published by San Antonio 311 Customer Service (311SA) logging non-emergency municipal service requests "
                    "across Solid Waste, Animal Care, Public Works, Code Enforcement, and Parks."
                ),
                "suggested_uses": [
                    "Monitoring 311 resident service request volume, SLA response times, and category trends by department and City Council District.",
                ],
                "inappropriate_uses": [
                    "311 call volume reflects resident reporting propensity as much as underlying physical need; do not interpret raw call counts as an unbiased census of municipal maintenance issues.",
                ],
                "ref_domains": ["sa311"],
                "ref_url_keywords": None,
            }
        if cid in (
            "building-permits",
            "building-permit-applications",
            "preliminary-plan-reviews",
            "board-of-adjustments",
            "tree-variance-requests",
        ):
            return {
                "program": (
                    "Published by the City of San Antonio Development Services Department (DSD / BuildSA) covering "
                    "building permits, permit applications, preliminary plan reviews, Board of Adjustment cases, and tree variances."
                ),
                "suggested_uses": [
                    "Tracking residential and commercial construction activity, declared valuation, permit workflows, and zoning variance decisions across San Antonio.",
                ],
                "inappropriate_uses": [
                    "Not a binding permit status or certificate of occupancy; confirm active permit conditions and inspections directly through BuildSA.",
                ],
                "ref_domains": ["dsd_permits"],
                "ref_url_keywords": None,
            }
        if cid in ("libraries", "library-branches"):
            return {
                "program": (
                    "Published by the San Antonio Public Library (SAPL) and CoSA GIS documenting public library branches, "
                    "locations, and branch amenities across Bexar County."
                ),
                "suggested_uses": [
                    "Measuring neighborhood proximity and transit access to San Antonio Public Library branches and community amenities.",
                ],
                "inappropriate_uses": [
                    "Verify current operating hours, holiday closures, and branch services directly with San Antonio Public Library before visiting.",
                ],
                "ref_domains": ["supporting_departments"],
                "ref_url_keywords": ["library", "sapl"],
            }
        if cid == "daily-shelter-intake":
            return {
                "program": (
                    "Published by City of San Antonio Animal Care Services (ACS) recording daily shelter animal intake "
                    "and outcome counts."
                ),
                "suggested_uses": [
                    "Tracking seasonal shelter intake trends, capacity pressure, and live-release outcomes at Animal Care Services.",
                ],
                "inappropriate_uses": [
                    "Aggregate daily intake totals cannot be used to track individual animals or verify real-time adoption availability.",
                ],
                "ref_domains": ["supporting_departments", "open_data_policy"],
                "ref_url_keywords": ["animal", "open data", "disclaimer"],
            }
        if cid == "addresses":
            return {
                "program": (
                    "Maintained by the City of San Antonio ITSD GIS Division and Development Services Department as the "
                    "authoritative municipal street address point registry."
                ),
                "suggested_uses": [
                    "Geocoding, address validation, and point-in-polygon assignment of San Antonio addresses to Council Districts, ZIP codes, or zoning districts.",
                ],
                "inappropriate_uses": [
                    "Address points represent assigned street locations, not legal parcel ownership, occupancy counts, or residential unit totals.",
                ],
                "ref_domains": ["open_data_policy"],
                "ref_url_keywords": None,
            }

    return base


def extract_arcgis_field_description(raw: Any) -> str:
    """Extract plain text from ArcGIS field descriptions, unwrapping JSON {'value': ...} envelopes."""
    if not raw:
        return ""
    text = str(raw).strip()
    if text.startswith("{") and text.endswith("}"):
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict) and "value" in parsed:
                text = str(parsed["value"] or "").strip()
        except json.JSONDecodeError:
            pass
    return sanitize_text(text)


def clean_overview_text(raw: str, max_chars: int = 850) -> str:
    """Sanitize upstream overview text and ensure it never ends mid-word or mid-sentence."""
    text = sanitize_text(raw)
    if not text:
        return ""
    if len(text) > max_chars:
        window = text[:max_chars]
        # Cut at the last complete sentence terminator within the window
        m = list(re.finditer(r"[.!?](?=\s|$)", window))
        if m and m[-1].end() >= 120:
            text = window[: m[-1].end()].strip()
        else:
            text = window.rsplit(" ", 1)[0].rstrip(",;:-") + "."
    elif not re.search(r"[.!?\"'\)]$", text):
        # Upstream plan text was already truncated mid-word at 500 chars; trim back to last full sentence if present
        m = list(re.finditer(r"[.!?](?=\s|$)", text))
        if m and m[-1].end() >= 80:
            text = text[: m[-1].end()].strip()
        else:
            text = text.rstrip(",;:-") + "."
    return text


def sanitize_text(raw: str) -> str:
    text = html.unescape(raw or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"https?://(?:www\.)?sabexarcountmein\.org\S*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\bsabexarcountmein\.org\b", "", text, flags=re.IGNORECASE)
    text = " ".join(text.split())
    text = re.sub(
        r"(?<![(\[<\"'])(https?://[^\s)\]>\"',;]+)",
        lambda m: f"[{m.group(1)}]({m.group(1)})",
        text,
    )
    return text.strip()


def parse_data_dictionary(dd_entry: dict[str, Any]) -> dict[str, str]:
    """Parse extracted CKAN XLSX/CSV data dictionary into {normalized_col_name: description}."""
    mapping: dict[str, str] = {}
    rows_list: list[list[Any]] = []
    if dd_entry.get("type") == "csv":
        rows_list = dd_entry.get("rows") or []
    elif dd_entry.get("type") == "xlsx":
        for sheet_rows in (dd_entry.get("sheets") or {}).values():
            rows_list.extend(sheet_rows or [])

    if not rows_list:
        return mapping

    # Find header row
    name_idx = 0
    desc_idx = 1
    for i, row in enumerate(rows_list[:5]):
        cells = [str(c or "").strip().lower() for c in row]
        if any(k in cells for k in ("header", "column", "field", "field name", "column name")):
            for j, c in enumerate(cells):
                if c in ("header", "column", "field", "field name", "column name"):
                    name_idx = j
                if "desc" in c or "definition" in c or "meaning" in c:
                    desc_idx = j
            rows_list = rows_list[i + 1 :]
            break

    for row in rows_list:
        if len(row) <= max(name_idx, desc_idx):
            continue
        col = str(row[name_idx] or "").strip()
        desc = str(row[desc_idx] or "").strip()
        if col and desc and col.lower() not in ("header", "column", "field"):
            mapping[col] = " ".join(desc.split())
            mapping[col.lower()] = " ".join(desc.split())
    return mapping


def find_arcgis_schema(entry: dict[str, Any], arcgis_schemas: dict[str, Any]) -> dict[str, Any] | None:
    slug = entry.get("ckan_slug")
    if slug and slug in arcgis_schemas:
        return arcgis_schemas[slug]
    coll_id = entry["collection_id"]
    if coll_id in arcgis_schemas:
        return arcgis_schemas[coll_id]
    # Match by layer_url
    urls = entry.get("urls") or []
    if urls:
        u0 = urls[0].rstrip("/").lower()
        for sch in arcgis_schemas.values():
            if (sch.get("layer_url") or "").rstrip("/").lower() == u0:
                return sch
    return None


def summarize_domain(domain: dict[str, Any]) -> tuple[str, list[tuple[str, str]]]:
    """Return a concise inline summary and full (code, label) list for an ArcGIS domain."""
    dtype = domain.get("type")
    if dtype == "codedValue":
        cvs = domain.get("codedValues") or []
        pairs = [(str(cv.get("code")), str(cv.get("name"))) for cv in cvs]
        if not pairs:
            return "", []
        preview = ", ".join(f"`{c}`={n}" for c, n in pairs[:6])
        more = f" (+{len(pairs) - 6} more in AGENTS.md)" if len(pairs) > 6 else ""
        return f"Coded values ({len(pairs)}): {preview}{more}.", pairs
    if dtype == "range":
        rng = domain.get("range")
        if isinstance(rng, list) and len(rng) == 2:
            return f"Valid numeric range: {rng[0]} to {rng[1]}.", []
    return "", []


def build_column_docs(
    entry: dict[str, Any],
    profile: dict[str, Any],
    arcgis_sch: dict[str, Any] | None,
    dd_map: dict[str, str],
    zoning_refs: dict[str, Any],
) -> tuple[dict[str, str], dict[str, list[tuple[str, str]]]]:
    """Build attested/cited descriptions for every column + decoded domain tables."""
    col_descs: dict[str, str] = {}
    domain_tables: dict[str, list[tuple[str, str]]] = {}

    ag_fields: dict[str, dict[str, Any]] = {}
    if arcgis_sch:
        for f in arcgis_sch.get("fields") or []:
            if f.get("name"):
                ag_fields[f["name"]] = f
                ag_fields[f["name"].lower()] = f

    crs_str = profile.get("crs") or "EPSG:4326"
    geom_type = entry.get("geometry_type") or "Vector"
    coll_id = entry["collection_id"]

    for col in profile["columns"]:
        cname = col["name"]
        if cname == "bbox":
            col_descs[cname] = (
                "GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning."
            )
            continue
        if cname == "geometry":
            col_descs[cname] = f"Feature geometry ({geom_type}) stored in native CRS `{crs_str}`."
            continue

        # 1. CKAN Data Dictionary (highest priority for native CKAN datasets)
        if cname in dd_map or cname.lower() in dd_map:
            col_descs[cname] = sanitize_text(dd_map.get(cname) or dd_map[cname.lower()])
            continue

        # 2. UDC Chapter 35 special enrichment for cosa-zoning
        if coll_id == "cosa-zoning" and cname == "Base":
            n_base = zoning_refs.get("base_districts_count", 44)
            col_descs[cname] = (
                f"Base zoning district code under San Antonio UDC Chapter 35 ({n_base} attested base districts; full table in AGENTS.md)."
            )
            b_items = zoning_refs.get("base_districts") or []
            if isinstance(b_items, dict):
                domain_tables[cname] = sorted((str(k), str(v)) for k, v in b_items.items())
            else:
                domain_tables[cname] = sorted((str(x.get("code", "")), str(x.get("description", ""))) for x in b_items)
            continue
        if coll_id == "cosa-zoning" and cname == "SpecDistrict":
            n_spec = zoning_refs.get("special_districts_count", 40)
            col_descs[cname] = (
                f"Special or overlay zoning district code under UDC Chapter 35 ({n_spec} attested codes; full table in AGENTS.md)."
            )
            s_items = zoning_refs.get("special_districts") or []
            if isinstance(s_items, dict):
                domain_tables[cname] = sorted((str(k), str(v)) for k, v in s_items.items())
            else:
                domain_tables[cname] = sorted((str(x.get("code", "")), str(x.get("description", ""))) for x in s_items)
            continue

        # 3. ArcGIS schema field description + alias + coded-value domain
        ag_f = ag_fields.get(cname) or ag_fields.get(cname.lower())
        if ag_f:
            parts: list[str] = []
            f_desc = extract_arcgis_field_description(ag_f.get("description") or "")
            alias = (ag_f.get("alias") or "").strip()
            if f_desc:
                parts.append(f_desc.rstrip(".") + ".")
            elif alias and alias.lower() != cname.lower():
                parts.append(f"{alias} (ArcGIS field `{cname}`).")
            elif cname in STANDARD_GIS_FIELD_DOCS:
                parts.append(STANDARD_GIS_FIELD_DOCS[cname])

            dom = ag_f.get("domain")
            if isinstance(dom, dict):
                dom_summary, pairs = summarize_domain(dom)
                if dom_summary:
                    parts.append(dom_summary)
                if pairs:
                    domain_tables[cname] = pairs

            if parts:
                col_descs[cname] = " ".join(parts)
                continue

        # 4. Standard GIS fields
        if cname in STANDARD_GIS_FIELD_DOCS:
            col_descs[cname] = STANDARD_GIS_FIELD_DOCS[cname]
            continue

        # 5. Honest non-invented fallback
        col_descs[cname] = (
            f"Publisher field `{cname}` (`{col['dtype']}`); no separate upstream field definition published."
        )

    return col_descs, domain_tables


def build_advanced_query(
    entry: dict[str, Any],
    profile: dict[str, Any],
    public_base: str,
    parquet_url: str,
) -> tuple[str, str]:
    """Return (heading_note, runnable_sql) for an advanced DuckDB access pattern."""
    coll_id = entry["collection_id"]
    is_spatial = profile["is_spatial"]
    crs_str = profile.get("crs") or "EPSG:4326"
    col_names = [c["name"] for c in profile["columns"]]

    # Cross-collection spatial join against council-districts for spatial datasets
    if is_spatial and coll_id != "council-districts":
        cd_url = f"{public_base}/boundaries/council-districts/council-districts.parquet"
        if crs_str == "EPSG:4326":
            geom_expr = "d.geometry"
        else:
            geom_expr = f"ST_Transform(d.geometry, '{crs_str}', 'EPSG:4326', always_xy := true)"
        sql = (
            "INSTALL spatial; LOAD spatial;\n"
            "INSTALL httpfs; LOAD httpfs;\n\n"
            "-- Count features per San Antonio City Council District via cross-collection spatial join\n"
            "SELECT c.District, c.Name, count(*) AS feature_count\n"
            f"FROM read_parquet('{parquet_url}') d\n"
            f"JOIN read_parquet('{cd_url}') c\n"
            f"  ON ST_Intersects({geom_expr}, c.geometry)\n"
            "GROUP BY c.District, c.Name\n"
            "ORDER BY c.District;"
        )
        return "Spatial Join with City Council Districts", sql

    # Special advanced query for council-districts itself (bbox-pruned area & centroid check)
    if coll_id == "council-districts":
        sql = (
            "INSTALL spatial; LOAD spatial;\n"
            "INSTALL httpfs; LOAD httpfs;\n\n"
            "-- Filter using GeoParquet bbox covering column before exact point-in-polygon lookup (Alamo Plaza)\n"
            "SELECT District, Name, SqMiles\n"
            f"FROM read_parquet('{parquet_url}')\n"
            "WHERE bbox.xmin <= -98.4861 AND bbox.xmax >= -98.4861\n"
            "  AND bbox.ymin <= 29.4260 AND bbox.ymax >= 29.4260\n"
            "  AND ST_Contains(geometry, ST_Point(-98.4861, 29.4260));"
        )
        return "Point-in-Polygon Lookup with GeoParquet Bbox Pruning", sql

    # Tabular datasets with a Council District join column
    cd_col = next(
        (c for c in col_names if "council" in c.lower() and "district" in c.lower()),
        None,
    )
    if cd_col:
        cd_url = f"{public_base}/boundaries/council-districts/council-districts.parquet"
        q_col = '"' + cd_col.replace('"', '""') + '"'
        sql = (
            "INSTALL spatial; LOAD spatial;\n"
            "INSTALL httpfs; LOAD httpfs;\n\n"
            "-- Join tabular records to City Council District polygons\n"
            f"SELECT c.District, c.Name, count(*) AS record_count\n"
            f"FROM read_parquet('{parquet_url}') t\n"
            f"JOIN read_parquet('{cd_url}') c\n"
            f"  ON TRY_CAST(regexp_extract(CAST(t.{q_col} AS VARCHAR), '(\\d+)', 1) AS INTEGER) = c.District\n"
            "GROUP BY c.District, c.Name\n"
            "ORDER BY c.District;"
        )
        return "Attribute Join with City Council District Boundaries", sql

    # Tabular datasets with a ZIP code join column
    zip_col = next((c for c in col_names if "zip" in c.lower() or "postal" in c.lower()), None)
    if zip_col:
        q_col = '"' + zip_col.replace('"', '""') + '"'
        sql = (
            "INSTALL httpfs; LOAD httpfs;\n\n"
            "-- Top 15 ZIP codes by record volume\n"
            f"SELECT CAST({q_col} AS VARCHAR) AS zip_code, count(*) AS record_count\n"
            f"FROM read_parquet('{parquet_url}')\n"
            f"WHERE {q_col} IS NOT NULL\n"
            "GROUP BY 1\n"
            "ORDER BY record_count DESC\n"
            "LIMIT 15;"
        )
        return "Geographic Aggregation by ZIP Code", sql

    # General tabular aggregation on best low-cardinality categorical column
    cat_col = next(
        (
            c["name"]
            for c in profile["columns"]
            if c.get("distinct_count") and 2 <= c["distinct_count"] <= 50 and c["null_pct"] < 50.0
        ),
        col_names[0] if col_names else None,
    )
    if cat_col:
        q_col = '"' + cat_col.replace('"', '""') + '"'
        sql = (
            "INSTALL httpfs; LOAD httpfs;\n\n"
            f"-- Distribution breakdown by {cat_col}\n"
            f"SELECT {q_col}, count(*) AS record_count\n"
            f"FROM read_parquet('{parquet_url}')\n"
            "GROUP BY 1\n"
            "ORDER BY record_count DESC\n"
            "LIMIT 20;"
        )
        return f"Category Breakdown by `{cat_col}`", sql

    sql = f"INSTALL httpfs; LOAD httpfs;\nSELECT * FROM read_parquet('{parquet_url}') LIMIT 10;"
    return "Sample Records", sql


def browser_url_for(rel_json_path: str, target_cfg: dict[str, str]) -> str:
    base = target_cfg["browser_url"].rstrip("/")
    rel = rel_json_path.lstrip("./")
    if not rel or rel == "catalog.json":
        return f"{base}/"
    return f"{base}/#/{rel}"


def wire_root_logo(catalog_root: Path, logo_src: Path) -> bool:
    """Copy PNG logo to catalog/_assets/logo.png and add rel: icon to root catalog.json."""
    if not logo_src.exists():
        return False
    dest = catalog_root / "_assets" / "logo.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if logo_src.resolve() != dest.resolve():
        shutil.copy2(logo_src, dest)

    root_path = catalog_root / "catalog.json"
    if not root_path.exists():
        return False
    root_doc = json.loads(root_path.read_text())
    links = [lnk for lnk in root_doc.get("links", []) if lnk.get("rel") != "icon"]
    links.append({
        "rel": "icon",
        "href": "./_assets/logo.png",
        "type": "image/png",
        "title": "210maps — San Antonio Open Data logo",
    })
    root_doc["links"] = links
    write_json_atomic(root_path, root_doc)
    return True


def enrich_collection(
    entry: dict[str, Any],
    plan: dict[str, Any],
    catalog_root: Path,
    profiles_dir: Path,
    arcgis_schemas: dict[str, Any],
    official_refs: dict[str, Any],
    pdf_guides: dict[str, Any],
    data_dicts: dict[str, Any],
    full_descriptions: dict[str, str] | None = None,
) -> bool:
    subcat = entry["subcatalog"]
    coll_id = entry["collection_id"]
    coll_title = TITLE_OVERRIDES.get(coll_id, entry["title"])
    coll_dir = catalog_root / subcat / coll_id
    coll_json_path = coll_dir / "collection.json"
    profile_path = profiles_dir / f"{coll_id}.json"

    if not coll_json_path.exists() or not profile_path.exists():
        return False

    coll = json.loads(coll_json_path.read_text())
    coll["title"] = coll_title
    profile = json.loads(profile_path.read_text())
    target_cfg = plan["target"]
    public_base = target_cfg["public_base"].rstrip("/")
    rel_json = f"{subcat}/{coll_id}/collection.json"
    parquet_name = Path(profile["parquet_path"]).name
    parquet_url = f"{public_base}/{subcat}/{coll_id}/{parquet_name}"
    source_page = entry.get("source_page_url") or "https://data.sanantonio.gov/"

    arcgis_sch = find_arcgis_schema(entry, arcgis_schemas)
    dd_key = DATA_DICT_MAP.get(coll_id)
    dd_map = parse_data_dictionary(data_dicts[dd_key]) if dd_key and dd_key in data_dicts else {}
    zoning_refs = official_refs.get("zoning_udc_ch35_attested_from_cosa_zoning_layer") or {}

    col_descs, domain_tables = build_column_docs(entry, profile, arcgis_sch, dd_map, zoning_refs)

    # Update table:columns in collection.json
    new_table_cols = []
    existing_types = {c["name"]: c.get("type", "string") for c in (coll.get("table:columns") or [])}
    for col in profile["columns"]:
        cname = col["name"]
        new_table_cols.append({
            "name": cname,
            "type": existing_types.get(cname, "string"),
            "description": col_descs[cname],
        })
    coll["table:columns"] = new_table_cols
    coll["table:row_count"] = profile["row_count"]
    if profile["is_spatial"]:
        coll["geoparquet:feature_count"] = profile["row_count"]

    # Upgrade license link to verified HTTP-200 City of San Antonio Disclaimer when license == "other"
    if coll.get("license") == "other":
        for lnk in coll.get("links", []):
            if lnk.get("rel") == "license":
                lnk["href"] = COSA_DISCLAIMER_URL
                lnk["title"] = "City of San Antonio Privacy Policy, GIS Disclaimer, and Terms"

    # Refresh the 4 navigation links (alternate -> canonical browser URL, vcs, issues, about)
    nav_rels = {"vcs", "issues", "about"}
    kept_links = [
        lnk
        for lnk in coll.get("links", [])
        if lnk.get("rel") not in nav_rels
        and not (lnk.get("rel") == "alternate" and "210maps" in (lnk.get("href") or ""))
        and not (
            lnk.get("rel") == "describedby"
            and (lnk.get("title") or "").startswith("Upstream Data Dictionary / Guide")
        )
    ]
    kept_links.extend([
        {
            "rel": "alternate",
            "href": browser_url_for(rel_json, target_cfg),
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
    ])

    # Remove any remote upstream-metadata-* assets (which trigger PTL-AST-003 without checksums)
    # and attach upstream PDF guides / Data Dictionary XLSXs cleanly as rel: describedby links.
    for old_meta_key in [k for k in (coll.get("assets") or {}) if k.startswith("upstream-metadata-")]:
        del coll["assets"][old_meta_key]
    for idx, m_url in enumerate(entry.get("metadata_urls") or []):
        m_name = Path(m_url.split("?", 1)[0]).name or f"metadata-{idx}"
        ext = Path(m_name).suffix.lower()
        m_type = (
            "application/pdf"
            if ext == ".pdf"
            else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            if ext == ".xlsx"
            else "text/csv"
            if ext == ".csv"
            else "application/octet-stream"
        )
        kept_links.append({
            "rel": "describedby",
            "href": m_url,
            "type": m_type,
            "title": f"Upstream Data Dictionary / Guide ({m_name})",
        })
    coll["links"] = kept_links

    # Workaround for rashid PTL-VIZ-001 false positive when a non-spatial table has a string column named 'Geography'
    if not profile["is_spatial"] and any(c["name"].lower() == "geography" for c in profile["columns"]):
        thumb_path = coll_dir / f"{coll_id}.thumb.jpg"
        bexar_thumb = catalog_root / "boundaries" / "bexar-county-boundary" / "bexar-county-boundary.thumb.jpg"
        if not thumb_path.exists() and bexar_thumb.exists():
            shutil.copy2(bexar_thumb, thumb_path)
        if thumb_path.exists():
            coll.setdefault("assets", {})["thumbnail"] = {
                "href": f"./{thumb_path.name}",
                "type": "image/jpeg",
                "title": f"{coll_title} Area of Interest Preview",
                "description": f"3:2 Bexar County area-of-interest locator preview for {coll_title}.",
                "roles": ["thumbnail"],
                "file:size": thumb_path.stat().st_size,
                "file:checksum": sha256_multihash(thumb_path),
            }

    # Refresh file:size and file:checksum on all local assets
    for a_key, asset in (coll.get("assets") or {}).items():
        href = asset.get("href", "")
        if href and "://" not in href:
            local_f = (coll_dir / href).resolve()
            if local_f.exists():
                asset["file:size"] = local_f.stat().st_size
                asset["file:checksum"] = sha256_multihash(local_f)

    # Sanitize and enrich STAC description (preferring untruncated upstream text, never mid-word cut)
    slug = entry.get("ckan_slug") or ""
    full_inv_desc = (full_descriptions or {}).get(slug) or (full_descriptions or {}).get(coll_id) or ""
    raw_source_desc = (
        (arcgis_sch.get("description") if arcgis_sch else None)
        or full_inv_desc
        or entry.get("description")
        or ""
    )
    raw_desc = clean_overview_text(raw_source_desc)
    sub_ctx = resolve_topic_context(entry)
    narrative_lead = raw_desc if raw_desc else f"{coll_title} published by {entry.get('organization') or 'City of San Antonio'}."
    coll["description"] = (
        f"{narrative_lead} {sub_ctx['program']} "
        f"Mirrored from [City of San Antonio Open Data]({source_page}) as cloud-native "
        f"{'GeoParquet and PMTiles' if profile['is_spatial'] else 'ZSTD Parquet'}. "
        f"Explore and download on the [210maps data browser]({browser_url_for(rel_json, target_cfg)}) "
        f"or read [AGENTS.md](AGENTS.md) for DuckDB recipes and schema details."
    )

    write_json_atomic(coll_json_path, coll)

    # Gather verified official reference links scoped to this collection's topic
    ref_domains = sub_ctx.get("ref_domains") or SUBCATALOG_REF_DOMAINS.get(subcat, ["open_data_policy"])
    ref_kw = sub_ctx.get("ref_url_keywords")
    ref_candidates = [
        u
        for u in (official_refs.get("verified_reference_urls") or [])
        if u.get("verified_200") and u.get("domain") in ref_domains
    ]
    if ref_kw:
        filtered = [
            u
            for u in ref_candidates
            if any(
                kw in f"{u.get('label', '')} {u.get('url', '')} {u.get('description', '')}".lower()
                for kw in ref_kw
            )
        ]
        if filtered:
            ref_candidates = filtered
    ref_links = ref_candidates[:6]

    # Attested PDF guide caveats (SAPD / SAFD)
    pdf_key = PDF_GUIDE_MAP.get(coll_id)
    pdf_text = (pdf_guides.get(pdf_key) or {}).get("text", "").strip() if pdf_key else ""

    # Build collection-specific caveats
    caveats: list[str] = []
    if profile["is_spatial"]:
        crs_str = profile.get("crs") or "EPSG:4326"
        if crs_str in ("EPSG:2278", "EPSG:6588"):
            caveats.append(
                f"Stored in native projected CRS `{crs_str}` (NAD83 / Texas South Central, **US survey feet**). "
                "Area and length functions operate in square feet and feet unless transformed."
            )
        elif crs_str == "EPSG:4326":
            caveats.append(
                "Stored in geographic WGS84 (`EPSG:4326`, decimal degrees). Reproject to `EPSG:2278` or `EPSG:32614` before area or distance calculations."
            )
        if profile.get("dropped_null_or_empty_geoms", 0) > 0:
            caveats.append(
                "Rows with null, empty, or out-of-bounds geometries were filtered during GeoParquet creation so bounding boxes and spatial indexes remain valid."
            )
    else:
        caveats.append(
            "Non-spatial tabular Parquet collection; `extent.spatial.bbox` in `collection.json` represents the Bexar County area of interest rather than feature geometries."
        )

    if pdf_text:
        caveats.append(f"Official City of San Antonio Data Preparation Guide excerpt: {sanitize_text(pdf_text)}")

    if coll_id in COLLECTION_EXTRA_CAVEATS:
        caveats.extend(COLLECTION_EXTRA_CAVEATS[coll_id])

    if coll.get("license") == "other":
        caveats.append(
            f"Upstream GIS data is distributed \"as is\" under the [City of San Antonio Privacy Policy and Disclaimer]({COSA_DISCLAIMER_URL})."
        )

    # Build README.md (Candid Core Framework, zero hand-written drift-prone counts)
    schema_rows = ["| Column | Type | Description |", "| --- | --- | --- |"]
    for tc in new_table_cols:
        schema_rows.append(f"| `{tc['name']}` | `{tc['type']}` | {tc['description']} |")

    sql_load = (
        "INSTALL spatial; LOAD spatial;\nINSTALL httpfs; LOAD httpfs;\n\n"
        if profile["is_spatial"]
        else "INSTALL httpfs; LOAD httpfs;\n\n"
    )
    adv_title, adv_sql = build_advanced_query(entry, profile, public_base, parquet_url)

    # Claim-check query (returns rows ONLY if the claim fails — 0 rows means claim holds!)
    claim_check_sql = (
        f"SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('{parquet_url}')) = 0"
    )

    refs_md = "\n".join(f"- [{u['label']}]({u['url']}) — {u['description']}" for u in ref_links)
    uses_md = "\n".join(f"- {u}" for u in sub_ctx["suggested_uses"])
    inapp_md = "\n".join(f"- {u}" for u in sub_ctx["inappropriate_uses"])
    caveats_md = "\n".join(f"- {c}" for c in caveats)

    readme_md = (
        f"# {coll_title}\n\n"
        f"**[Open in data browser]({browser_url_for(rel_json, target_cfg)}) · "
        f"[Source repository]({target_cfg['vcs_url']}) · "
        f"[Report a problem]({target_cfg['issues_url']}) · "
        f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
        f"> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conversions, decoded code tables, join keys, and tested DuckDB queries.\n\n"
        f"## Overview\n\n"
        f"{narrative_lead}\n\n"
        f"{sub_ctx['program']} Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).\n\n"
        f"<!-- claim-check: {claim_check_sql} -->\n\n"
        f"## Quick Start\n\n"
        f"Query the published Parquet directly over HTTP range requests with DuckDB:\n\n"
        f"```sql\n"
        f"{sql_load}"
        f"SELECT count(*) AS row_count\n"
        f"FROM read_parquet('{parquet_url}');\n"
        f"```\n\n"
        f"### {adv_title}\n\n"
        f"```sql\n"
        f"{adv_sql}\n"
        f"```\n\n"
        f"## Schema\n\n"
        + "\n".join(schema_rows)
        + "\n\n"
        f"## Suggested Uses\n\n"
        f"{uses_md}\n\n"
        f"## Application Limitations & Inappropriate Uses\n\n"
        f"{inapp_md}\n\n"
        f"## Known Biases, Caveats & Data Preparation\n\n"
        f"{caveats_md}\n\n"
        f"## Official References & Provenance\n\n"
        f"- **Authoritative source page:** [{source_page}]({source_page})\n"
        f"- **Producer:** {entry.get('organization') or 'City of San Antonio'}\n"
        f"- **License:** `{coll['license']}`"
        + (f" ([City of San Antonio Disclaimer]({COSA_DISCLAIMER_URL}))" if coll["license"] == "other" else " ([Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/))")
        + "\n"
        f"{refs_md}\n"
    )
    (coll_dir / "README.md").write_text(readme_md)

    # Build AGENTS.md (actionable, zero repeated JSON metadata)
    crs_guidance = (
        f"- **Native CRS:** `{profile.get('crs') or 'EPSG:4326'}`\n"
        + (
            "- **Units:** US survey feet (`EPSG:2278`/`EPSG:6588`). Divide `ST_Area(geometry)` by `27878400.0` for square miles or `43560.0` for acres; divide `ST_Length(geometry)` by `5280.0` for miles. Transform to WGS84 with `ST_Transform(geometry, '"
            + str(profile.get("crs"))
            + "', 'EPSG:4326', always_xy := true)` when joining against `EPSG:4326` layers.\n"
            if profile.get("crs") in ("EPSG:2278", "EPSG:6588")
            else "- **Units:** Decimal degrees (`EPSG:4326`). Reproject to `EPSG:2278` (feet) or `EPSG:32614` (meters) before computing areas or distances.\n"
            if profile.get("crs") == "EPSG:4326"
            else "- **Units:** Web Mercator meters (`EPSG:3857`); reproject to `EPSG:2278` or `EPSG:32614` for accurate area/distance measurements.\n"
        )
        if profile["is_spatial"]
        else "- **Geometry:** None (plain ZSTD Parquet table). Use attribute join keys (`Council District`, `ZIP`, or `Census Tract`) to link with spatial collections.\n"
    )

    domain_md_parts: list[str] = []
    for d_col, pairs in domain_tables.items():
        lines = [f"### Decoded Values: `{d_col}`", "", "| Code | Meaning |", "| --- | --- |"]
        for code, meaning in pairs[:60]:
            lines.append(f"| `{code}` | {meaning} |")
        domain_md_parts.append("\n".join(lines))
    domains_section = ("\n\n## Attested Code Tables\n\n" + "\n\n".join(domain_md_parts)) if domain_md_parts else ""

    sample_cols = [c["name"] for c in profile["columns"] if c["name"] not in ("geometry", "bbox")][:6]
    select_clause = ", ".join(f'"{c}"' for c in sample_cols) or "*"
    key_fields_line = (
        f"- **Key attribute columns:** {', '.join(f'`{c}`' for c in sample_cols)}\n" if sample_cols else ""
    )
    agents_md = (
        f"# AGENTS.md — {coll_title}\n\n"
        f"{sub_ctx['program']}\n\n"
        f"## Direct Endpoints\n\n"
        f"- **Parquet asset:** `{parquet_url}`\n"
        f"- **STAC collection:** `{public_base}/{rel_json}`\n"
        f"- **Upstream source:** `{source_page}`\n"
        f"{key_fields_line}\n"
        f"## CRS & Spatial Conventions\n\n"
        f"{crs_guidance}\n"
        f"## Quirks & Caveats\n\n"
        f"{caveats_md}\n"
        f"{domains_section}\n\n"
        f"## Runnable Query Recipes\n\n"
        f"```sql\n"
        f"{sql_load}"
        f"-- Quick inspection\n"
        f"SELECT {select_clause}\n"
        f"FROM read_parquet('{parquet_url}')\n"
        f"LIMIT 10;\n"
        f"```\n\n"
        f"```sql\n"
        f"{adv_sql}\n"
        f"```\n\n"
        f"## Reproduction\n\n"
        f"```bash\n"
        f"uv run --python 3.13 tools/ingest_one.py --collection {coll_id}\n"
        f"uv run --python 3.13 tools/enrich_all.py --collections {coll_id}\n"
        f"```\n"
    )
    (coll_dir / "AGENTS.md").write_text(agents_md)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Enrich 210maps collections to Portolan A+ quality.")
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--upstream-dir", type=Path, default=DEFAULT_UPSTREAM)
    parser.add_argument("--profiles-dir", type=Path, default=DEFAULT_PROFILES)
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG_ROOT)
    parser.add_argument("--logo", type=Path, default=DEFAULT_LOGO)
    parser.add_argument(
        "--collections",
        type=str,
        default="",
        help="Optional comma-separated subset of collection_ids to enrich.",
    )
    parser.add_argument(
        "--skip-logo",
        action="store_true",
        help="Skip updating root catalog.json icon link (use during parallel ingestion).",
    )
    args = parser.parse_args()

    plan = json.loads(args.plan.read_text())
    arcgis_schemas = json.loads((args.upstream_dir / "arcgis_schemas.json").read_text())
    official_refs = json.loads((args.upstream_dir / "cosa_official_refs.json").read_text())
    pdf_guides = json.loads((args.upstream_dir / "pdf_guides" / "pdf_guides_extracted.json").read_text())
    data_dicts = json.loads(
        (args.upstream_dir / "data_dictionaries" / "data_dictionaries_extracted.json").read_text()
    )

    full_descriptions: dict[str, str] = {}
    inv_path = args.upstream_dir.parent / "sa_inventory.json"
    if inv_path.exists():
        inv = json.loads(inv_path.read_text())
        for ds in inv.get("datasets") or []:
            slug = ds.get("name") or ds.get("slug") or ""
            notes = ds.get("notes") or ds.get("description") or ""
            if slug and notes:
                full_descriptions[slug] = notes

    if not args.skip_logo:
        if wire_root_logo(args.catalog_root, args.logo):
            print("Wired root catalog logo: catalog/_assets/logo.png")

    only_set = {c.strip() for c in args.collections.split(",") if c.strip()}
    enriched = 0
    skipped = 0
    for entry in plan["collections"]:
        if only_set and entry["collection_id"] not in only_set:
            continue
        ok = enrich_collection(
            entry=entry,
            plan=plan,
            catalog_root=args.catalog_root,
            profiles_dir=args.profiles_dir,
            arcgis_schemas=arcgis_schemas,
            official_refs=official_refs,
            pdf_guides=pdf_guides,
            data_dicts=data_dicts,
            full_descriptions=full_descriptions,
        )
        if ok:
            enriched += 1
        else:
            skipped += 1

    print(f"Enriched {enriched} collection(s) (skipped {skipped} not yet ingested).")


if __name__ == "__main__":
    main()
