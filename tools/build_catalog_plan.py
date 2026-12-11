#!/usr/bin/env python3
"""Build catalog_plan.json deterministically from sa_inventory.json + bonus CoSA AGOL layers.

Every dataset in sa_inventory.json must be either explicitly mapped into one of the
8 thematic subcatalogs or explicitly excluded with a reason (zero silent drops).
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_INVENTORY = WORK_DIR / "sa_inventory.json"
DEFAULT_OUTPUT = WORK_DIR / "catalog_plan.json"

SUBCATALOGS: dict[str, dict[str, str]] = {
    "boundaries": {
        "title": "Boundaries & Governance",
        "description": "Municipal limits, City Council districts, Bexar County boundaries, school districts, annexation history, and neighborhood boundaries for San Antonio, Texas.",
    },
    "zoning-land-use": {
        "title": "Zoning & Land Use",
        "description": "City of San Antonio zoning districts, future land use, SA Tomorrow sub-area plans, historic preservation districts, special overlays, and subdivision plats.",
    },
    "transportation": {
        "title": "Transportation & Mobility",
        "description": "Streets, sidewalks, pavement condition, bicycle facilities, traffic signs and supports, Vision Zero corridors, school zones, and downtown parking.",
    },
    "infrastructure-utilities": {
        "title": "Infrastructure, Parks & Sensors",
        "description": "Stormwater drainage networks, Infrastructure Management Program (IMP) projects, municipal bond projects, parks and trails, and SmartSA streetlight sensor data.",
    },
    "public-safety": {
        "title": "Public Safety",
        "description": "San Antonio Police Department (SAPD) and San Antonio Fire Department (SAFD) service records, fire stations, response districts, and public safety facilities.",
    },
    "city-services-permits": {
        "title": "City Services & Permits",
        "description": "SA311 service requests, address points, Development Services building permits and plan reviews, Board of Adjustment cases, public libraries, and animal shelter intake.",
    },
    "economy-demographics": {
        "title": "Economy & Demographics",
        "description": "Census tract equity indicators, Tax Increment Reinvestment Zones (TIRZ), Opportunity Zones, economic development incentives, employment, income, and business metrics.",
    },
    "public-health": {
        "title": "Public Health",
        "description": "San Antonio Metropolitan Health District and Bexar County COVID-19 surveillance, lab testing, vaccinations, mortality archives, and public health timelines.",
    },
}

# Explicit mapping: ckan_slug -> (subcatalog, collection_id, clean_title)
SLUG_MAP: dict[str, tuple[str, str, str]] = {
    # --- boundaries ---
    "cosa-boundary": ("boundaries", "cosa-boundary", "City of San Antonio Boundary"),
    "council-districts": ("boundaries", "council-districts", "City Council Districts"),
    "redistricted-council-districts-2022": (
        "boundaries",
        "redistricted-council-districts-2022",
        "Redistricted City Council Districts (2022)",
    ),
    "etj-cosa": ("boundaries", "etj-cosa", "City of San Antonio Extraterritorial Jurisdiction (ETJ)"),
    "etj-other-cities": (
        "boundaries",
        "etj-other-cities",
        "Other Cities Extraterritorial Jurisdiction (ETJ)",
    ),
    "other-cities-towns": (
        "boundaries",
        "other-cities-towns",
        "Other Cities and Towns in Bexar County",
    ),
    "annexation-ordinances": ("boundaries", "annexation-ordinances", "Annexation Ordinances"),
    "limitedannexation": ("boundaries", "limited-annexation", "Limited Purpose Annexation Areas"),
    "non-annexation-agreements": (
        "boundaries",
        "non-annexation-agreements",
        "Non-Annexation Agreements",
    ),
    "interlocal-agreement": ("boundaries", "interlocal-agreements", "Interlocal Agreements"),
    "neighborhood-associations": (
        "boundaries",
        "neighborhood-associations",
        "Neighborhood Associations",
    ),
    "community-organizations": ("boundaries", "community-organizations", "Community Organizations"),
    "cosa-imagery-areas": ("boundaries", "cosa-imagery-areas", "CoSA Aerial Imagery Coverage Areas"),
    "city_hall": ("boundaries", "city-hall", "San Antonio City Hall"),
    # --- zoning-land-use ---
    "cosa-zoning1": ("zoning-land-use", "cosa-zoning", "CoSA Zoning Districts"),
    "future-land-use": ("zoning-land-use", "future-land-use", "Future Land Use"),
    "sector-plan-landuse": ("zoning-land-use", "sector-plan-land-use", "Sector Plan Land Use"),
    "downtown-district-landuse": (
        "zoning-land-use",
        "downtown-district-land-use",
        "Downtown District Land Use",
    ),
    "central-business-district-cbd": (
        "zoning-land-use",
        "central-business-district",
        "Central Business District (CBD)",
    ),
    "satomorrowsubareaplans": (
        "zoning-land-use",
        "sa-tomorrow-subarea-plans",
        "SA Tomorrow Sub-Area Plans",
    ),
    "corridor-plans": ("zoning-land-use", "corridor-plans", "Corridor Plans"),
    "corridors": ("zoning-land-use", "corridors", "Corridor Overlay Districts"),
    "neighborhood-community-and-perimeter-plans": (
        "zoning-land-use",
        "neighborhood-community-perimeter-plans",
        "Neighborhood, Community, and Perimeter Plans",
    ),
    "neighborhood-conservation-districts": (
        "zoning-land-use",
        "neighborhood-conservation-districts",
        "Neighborhood Conservation Districts",
    ),
    "historic-districts": ("zoning-land-use", "historic-districts", "Historic Districts"),
    "historic-landmark-sites": (
        "zoning-land-use",
        "historic-landmark-sites",
        "Historic Landmark Sites",
    ),
    "alamo-viewshed": ("zoning-land-use", "alamo-viewshed", "Alamo Viewshed Protection Area"),
    "world-heritage-buffer": ("zoning-land-use", "world-heritage-buffer", "World Heritage Buffer Zone"),
    "mission-protection-overlay-district-mpod": (
        "zoning-land-use",
        "mission-protection-overlay-district",
        "Mission Protection Overlay District (MPOD)",
    ),
    "river-improvement-overlay-districts-rio": (
        "zoning-land-use",
        "river-improvement-overlay-districts",
        "River Improvement Overlay Districts (RIO)",
    ),
    "airport-hazard-overlay-district-ahod": (
        "zoning-land-use",
        "airport-hazard-overlay-district",
        "Airport Hazard Overlay District (AHOD)",
    ),
    "military-airport-overlay-zone-maoz": (
        "zoning-land-use",
        "military-airport-overlay-zone",
        "Military Airport Overlay Zone (MAOZ)",
    ),
    "military-lighting-overlay-district-mlod": (
        "zoning-land-use",
        "military-lighting-overlay-district",
        "Military Lighting Overlay District (MLOD)",
    ),
    "military-protection-area-mpa": (
        "zoning-land-use",
        "military-protection-area",
        "Military Protection Area (MPA)",
    ),
    "master-development-plans-mdp": (
        "zoning-land-use",
        "master-development-plans",
        "Master Development Plans (MDP)",
    ),
    "preliminaryplat": ("zoning-land-use", "preliminary-plats", "Preliminary Plats"),
    "recordedplat": ("zoning-land-use", "recorded-plats", "Recorded Plats"),
    "vapor-case-zone": ("zoning-land-use", "vapor-case-zone", "Vapor Intrusion Case Zones"),
    # --- transportation ---
    "cosa-sidewalks": ("transportation", "cosa-sidewalks", "CoSA Sidewalks"),
    "streets": ("transportation", "streets", "Street Centerlines"),
    "pavements": ("transportation", "pavements", "Pavement Condition Inventory"),
    "major-thoroughfare-plan-mtp": (
        "transportation",
        "major-thoroughfare-plan",
        "Major Thoroughfare Plan (MTP)",
    ),
    "bike-facilities": ("transportation", "bike-facilities", "Bicycle Facilities Network"),
    "crosswalks": ("transportation", "crosswalks", "Crosswalks"),
    "trafficsigns": ("transportation", "traffic-signs", "Traffic Signs"),
    "trafficsupports": ("transportation", "traffic-supports", "Traffic Sign Supports"),
    "traffic-speed-humps": ("transportation", "traffic-speed-humps", "Traffic Speed Humps"),
    "school-zones": ("transportation", "school-zones", "School Zones"),
    "lowwatercrossings": ("transportation", "low-water-crossings", "Low Water Crossings"),
    "pw-severe-bicyclist-injury-areas": (
        "transportation",
        "severe-bicyclist-injury-areas",
        "Vision Zero Severe Bicyclist Injury Areas",
    ),
    "pw-severe-pedestrian-injury-areas": (
        "transportation",
        "severe-pedestrian-injury-areas",
        "Vision Zero Severe Pedestrian Injury Areas",
    ),
    "pw-vision-zero-projects": (
        "transportation",
        "vision-zero-projects",
        "Vision Zero Safety Projects",
    ),
    "rowinspectorboundary": (
        "transportation",
        "row-inspector-boundaries",
        "Right-of-Way Inspector Boundaries",
    ),
    # --- infrastructure-utilities ---
    "stormwaterunderground": (
        "infrastructure-utilities",
        "stormwater-underground",
        "Underground Stormwater Pipes",
    ),
    "stormchannels": ("infrastructure-utilities", "storm-channels", "Stormwater Channels"),
    "storm-inlets": ("infrastructure-utilities", "storm-inlets", "Stormwater Inlets"),
    "manholes": ("infrastructure-utilities", "manholes", "Stormwater Manholes"),
    "outfalls": ("infrastructure-utilities", "outfalls", "Stormwater Outfalls"),
    "mandatory-detention-area": (
        "infrastructure-utilities",
        "mandatory-detention-areas",
        "Mandatory Detention Areas",
    ),
    "mandatory-lid-areas": (
        "infrastructure-utilities",
        "mandatory-lid-areas",
        "Mandatory Low Impact Development (LID) Areas",
    ),
    "atlas-14-precipitation-areas": (
        "infrastructure-utilities",
        "atlas-14-precipitation-areas",
        "NOAA Atlas 14 Precipitation Areas",
    ),
    "imp-street": ("infrastructure-utilities", "imp-streets", "IMP Street Projects (Lines)"),
    "imp-street-point": (
        "infrastructure-utilities",
        "imp-street-points",
        "IMP Street Projects (Points)",
    ),
    "imp-sidewalk": ("infrastructure-utilities", "imp-sidewalks", "IMP Sidewalk Projects (Lines)"),
    "imp-sidewalk-point": (
        "infrastructure-utilities",
        "imp-sidewalk-points",
        "IMP Sidewalk Projects (Points)",
    ),
    "imp-drainage": ("infrastructure-utilities", "imp-drainage", "IMP Drainage Projects (Lines)"),
    "imp-drainage-point": (
        "infrastructure-utilities",
        "imp-drainage-points",
        "IMP Drainage Projects (Points)",
    ),
    "imp-alley": ("infrastructure-utilities", "imp-alleys", "IMP Alley Projects (Lines)"),
    "imp-alley-point": (
        "infrastructure-utilities",
        "imp-alley-points",
        "IMP Alley Projects (Points)",
    ),
    "bond-project": ("infrastructure-utilities", "bond-projects", "Bond Projects (Current Points)"),
    "bond-project-line": (
        "infrastructure-utilities",
        "bond-project-line",
        "Bond Projects (Current Lines)",
    ),
    "bond-project-lines": ("infrastructure-utilities", "bond-project-lines", "Bond Project Lines"),
    "bond-project-lines-2012": (
        "infrastructure-utilities",
        "bond-project-lines-2012",
        "2012 Bond Project Lines",
    ),
    "bond-project-points": (
        "infrastructure-utilities",
        "bond-project-points",
        "Bond Project Points",
    ),
    "bond-project-points-2012": (
        "infrastructure-utilities",
        "bond-project-points-2012",
        "2012 Bond Project Points",
    ),
    "neighborhood-impr-bond-areas": (
        "infrastructure-utilities",
        "neighborhood-improvement-bond-areas",
        "Neighborhood Improvement Bond Areas",
    ),
    "cchip": ("infrastructure-utilities", "cchip", "CCHIP Capital Improvement Projects"),
    "park-boundaries": ("infrastructure-utilities", "park-boundaries", "City Park Boundaries"),
    "park-trails": ("infrastructure-utilities", "park-trails", "Park Trails"),
    "park-trailheads": ("infrastructure-utilities", "park-trailheads", "Park Trailheads"),
    "spark-sites": ("infrastructure-utilities", "spark-sites", "SPark School Park Sites"),
    # --- public-safety ---
    "sapd-calls-for-service": ("public-safety", "sapd-calls-for-service", "SAPD Calls for Service"),
    "sapd-offenses": ("public-safety", "sapd-offenses", "SAPD Reported Offenses"),
    "sapd-arrests": ("public-safety", "sapd-arrests", "SAPD Arrests"),
    "sapd-service-areas": ("public-safety", "sapd-service-areas", "SAPD Service Areas"),
    "sapd-districts": ("public-safety", "sapd-districts", "SAPD Patrol Districts"),
    "sapd-saffe-zones": ("public-safety", "sapd-saffe-zones", "SAPD SAFFE Zones"),
    "sapd-bike-patrol-districts": (
        "public-safety",
        "sapd-bike-patrol-districts",
        "SAPD Bike Patrol Districts",
    ),
    "fire-department-calls-for-service": (
        "public-safety",
        "safd-calls-for-service",
        "SAFD Calls for Service",
    ),
    "fire-department-inspections": (
        "public-safety",
        "safd-inspections",
        "SAFD Fire Inspections",
    ),
    "fire-department-arson-investigations": (
        "public-safety",
        "safd-arson-investigations",
        "SAFD Arson Investigations",
    ),
    "safd-areas": ("public-safety", "safd-areas", "SAFD Response Areas"),
    "safd-areas-of-responsibility": (
        "public-safety",
        "safd-areas-of-responsibility",
        "SAFD Areas of Responsibility",
    ),
    "safd-battalion-aor": (
        "public-safety",
        "safd-battalion-aor",
        "SAFD Battalion Areas of Responsibility",
    ),
    "public-safety-facilities": (
        "public-safety",
        "public-safety-facilities",
        "Public Safety Facilities",
    ),
    "good-neighbor-engagement-events": (
        "public-safety",
        "good-neighbor-engagement-events",
        "Good Neighbor Engagement Events",
    ),
    # --- city-services-permits ---
    "addresses": ("city-services-permits", "addresses", "San Antonio Address Points"),
    "preliminary-plan-reviews": (
        "city-services-permits",
        "preliminary-plan-reviews",
        "Preliminary Plan Review Meetings",
    ),
    "board-of-adjustments": (
        "city-services-permits",
        "board-of-adjustments",
        "Board of Adjustment Cases",
    ),
    "variance-requests": (
        "city-services-permits",
        "tree-variance-requests",
        "Tree Variance Requests",
    ),
    "daily-shelter-intake": (
        "city-services-permits",
        "daily-shelter-intake",
        "Animal Care Services Daily Shelter Intake",
    ),
    "libraries": ("city-services-permits", "libraries", "San Antonio Public Libraries"),
    # --- economy-demographics ---
    "tax-increment-reinvestment-zone-tirz": (
        "economy-demographics",
        "tax-increment-reinvestment-zones",
        "Tax Increment Reinvestment Zones (TIRZ)",
    ),
    "opportunity-zone": ("economy-demographics", "opportunity-zones", "Federal Opportunity Zones"),
    "inclusivegrowtharea": (
        "economy-demographics",
        "inclusive-growth-area",
        "Inclusive Growth Area",
    ),
    "inclusivegrowthareatiers": (
        "economy-demographics",
        "inclusive-growth-area-tiers",
        "Inclusive Growth Area Tiers",
    ),
    "access-to-capital": (
        "economy-demographics",
        "access-to-capital",
        "Access to Capital by Census Tract",
    ),
    "capital-data": (
        "economy-demographics",
        "capital-data",
        "Small Business Capital Data by Census Tract",
    ),
    "business-by-zip-code": (
        "economy-demographics",
        "business-by-zip-code",
        "Businesses by ZIP Code",
    ),
    "businesses-by-industry": (
        "economy-demographics",
        "businesses-by-industry",
        "Businesses by Industry",
    ),
    "economic-development-department-incentives-and-programs": (
        "economy-demographics",
        "economic-development-incentives",
        "Economic Development Incentives and Chapter 380 Programs",
    ),
    "economic-development-incentive-metrics": (
        "economy-demographics",
        "economic-development-incentive-metrics",
        "Economic Development Incentive Metrics",
    ),
    "small-business-economic-development-advocacy": (
        "economy-demographics",
        "sbeda-annual-report",
        "SBEDA Annual Report",
    ),
    "employment-data": ("economy-demographics", "employment-data", "San Antonio Employment Data"),
    "occupation-data": ("economy-demographics", "occupation-data", "San Antonio Occupation Data"),
    "median-income": ("economy-demographics", "median-income", "Median Household Income"),
    "income-computer-access": (
        "economy-demographics",
        "income-computer-access",
        "Household Income and Computer Access",
    ),
    "education-levels": ("economy-demographics", "education-levels", "Educational Attainment Levels"),
    "graduates-satx-and-peers": (
        "economy-demographics",
        "graduates-satx-and-peers",
        "College Graduates — San Antonio and Peer Cities",
    ),
    "gdp-satx-and-peer": (
        "economy-demographics",
        "gdp-satx-and-peers",
        "Gross Domestic Product — San Antonio and Peer Cities",
    ),
    "peer-city-industry-data": (
        "economy-demographics",
        "peer-city-industry-data",
        "Peer City Industry Comparison",
    ),
    "firm-ownership": ("economy-demographics", "firm-ownership", "Firm Ownership Demographics"),
    "satx-industry-clusters": (
        "economy-demographics",
        "satx-industry-clusters",
        "San Antonio Industry Clusters",
    ),
    "performance-metrics-outcomes": (
        "economy-demographics",
        "economic-performance-metrics",
        "Economic Development Performance Metrics and Outcomes",
    ),
    # --- public-health ---
    "bexar-county-covid-19-data-by-zip-code": (
        "public-health",
        "covid-19-cases-by-zip-code",
        "Bexar County COVID-19 Cases by ZIP Code",
    ),
    "covid-19-vaccinations-by-zipcode": (
        "public-health",
        "covid-19-vaccinations-by-zip-code",
        "COVID-19 Vaccinations by ZIP Code",
    ),
    "covid19-deaths-by-zip-code": (
        "public-health",
        "covid-19-deaths-by-zip-code",
        "COVID-19 Deaths by ZIP Code",
    ),
    "covid19_deaths_-byzipcode_lessthan5": (
        "public-health",
        "covid-19-deaths-by-zip-code-under-5",
        "COVID-19 Deaths by ZIP Code (Counts Under 5)",
    ),
    "covid-19-daily-surveillance-data-public": (
        "public-health",
        "covid-19-daily-surveillance",
        "COVID-19 Daily Surveillance Data",
    ),
    "covid-19-weekly-surveillance-data-public": (
        "public-health",
        "covid-19-weekly-surveillance",
        "COVID-19 Weekly Surveillance Data",
    ),
    "covid-19-weekly-data-public": (
        "public-health",
        "covid-19-weekly-data",
        "COVID-19 Weekly Summary Data",
    ),
    "covid-19-weekly-lab-testing-public": (
        "public-health",
        "covid-19-weekly-lab-testing",
        "COVID-19 Weekly Lab Testing Data",
    ),
    "age-groups-tracker": (
        "public-health",
        "covid-19-age-groups-tracker",
        "COVID-19 Cases and Deaths by Age Group",
    ),
    "race-ethnicity-tracker": (
        "public-health",
        "covid-19-race-ethnicity-tracker",
        "COVID-19 Cases and Deaths by Race and Ethnicity",
    ),
    "event-dates": ("public-health", "covid-19-event-dates", "COVID-19 Event Timeline"),
    "event-dates-public": (
        "public-health",
        "covid-19-event-dates-public",
        "COVID-19 Public Event Timeline",
    ),
    "vaccinations-county-stats-public": (
        "public-health",
        "covid-19-vaccinations-county-stats",
        "COVID-19 County Vaccination Statistics",
    ),
    "vaccinations-county-stats-public-share": (
        "public-health",
        "covid-19-vaccinations-county-stats-share",
        "COVID-19 County Vaccination Time Series",
    ),
    "vaccinations-weekly-totals-public-share": (
        "public-health",
        "covid-19-vaccinations-weekly-totals",
        "COVID-19 Weekly Vaccination Totals",
    ),
    "vaccinations_countystats_public": (
        "public-health",
        "covid-19-vaccinations-county-summary",
        "COVID-19 County Vaccination Summary",
    ),
}

# Handled specially (multi-resource splitting or deduplication)
SPECIAL_SLUGS = {"service-calls", "building-permits", "street-light-sensor-data"}

# Explicitly excluded downloadable datasets with reasons
EXCLUDED_DOWNLOADABLE: dict[str, str] = {
    "proposed-annexation-areas": "Empty ArcGIS layer (0 features).",
    "sidewalks": "Superseded duplicate of cosa-sidewalks (15 cols / Nov 30 vs 32 cols / Dec 6).",
    "311-all-service-calls": "Deduplicated into service-calls-311 (sourced from richer native CKAN allservicecalls.csv with 518,196 rows + Data Dictionary).",
}

# 8 bonus uncataloged public CoSA AGOL civic FeatureServers (verified 2026-12-06; BCAD_Parcels skipped at 728,673 polys > 500k cap)
BONUS_AGOL: list[dict] = [
    {
        "subcatalog": "public-safety",
        "collection_id": "fire-stations",
        "title": "San Antonio Fire Stations",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Fire_Stations/FeatureServer/0"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Fire_Stations/FeatureServer/0",
        "geometry_type": "Point",
        "native_crs": "EPSG:3857",
        "estimated_features": 54,
        "max_record_count": 1000,
        "organization": "San Antonio Fire Department / CoSA GIS",
        "license": "other",
        "description": "Locations of San Antonio Fire Department (SAFD) fire stations across San Antonio, published on CoSA ArcGIS Online.",
        "tags": ["fire stations", "SAFD", "public safety", "emergency response"],
    },
    {
        "subcatalog": "city-services-permits",
        "collection_id": "library-branches",
        "title": "San Antonio Public Library Branches (AGOL)",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/LibraryBranches/FeatureServer/0"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/LibraryBranches/FeatureServer/0",
        "geometry_type": "Point",
        "native_crs": "EPSG:2278",
        "estimated_features": 31,
        "max_record_count": 2000,
        "organization": "San Antonio Public Library / CoSA GIS",
        "license": "other",
        "description": "San Antonio Public Library (SAPL) branch locations (31 branches) from CoSA ArcGIS Online.",
        "tags": ["libraries", "SAPL", "city services", "civic facilities"],
    },
    {
        "subcatalog": "boundaries",
        "collection_id": "bexar-county-school-districts",
        "title": "Bexar County School Districts",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/BexarCountySchoolDistricts/FeatureServer/9"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/BexarCountySchoolDistricts/FeatureServer/9",
        "geometry_type": "Polygon",
        "native_crs": "EPSG:4326",
        "estimated_features": 20,
        "max_record_count": 2000,
        "organization": "City of San Antonio GIS / Bexar County",
        "license": "other",
        "description": "Independent School District (ISD) boundaries covering Bexar County, published on CoSA ArcGIS Online.",
        "tags": ["school districts", "ISD", "education", "boundaries"],
    },
    {
        "subcatalog": "boundaries",
        "collection_id": "bexar-county-boundary",
        "title": "Bexar County Boundary",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Boundary/FeatureServer/0"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Boundary/FeatureServer/0",
        "geometry_type": "Polygon",
        "native_crs": "EPSG:2278",
        "estimated_features": 1,
        "max_record_count": 2000,
        "organization": "City of San Antonio GIS / Bexar County",
        "license": "other",
        "description": "Official Bexar County outer administrative boundary polygon from CoSA ArcGIS Online.",
        "tags": ["Bexar County", "county boundary", "boundaries"],
    },
    {
        "subcatalog": "boundaries",
        "collection_id": "bexar-county-commissioner-precincts",
        "title": "Bexar County Commissioner Precincts",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Commissioner_Precincts/FeatureServer/0"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Bexar_County_Commissioner_Precincts/FeatureServer/0",
        "geometry_type": "Polygon",
        "native_crs": "EPSG:2278",
        "estimated_features": 4,
        "max_record_count": 2000,
        "organization": "City of San Antonio GIS / Bexar County",
        "license": "other",
        "description": "Bexar County Commissioners Court precinct boundaries (Precincts 1–4) from CoSA ArcGIS Online.",
        "tags": ["Bexar County", "precincts", "commissioners", "boundaries"],
    },
    {
        "subcatalog": "economy-demographics",
        "collection_id": "census-tracts-equity-variables",
        "title": "Bexar County Census Tracts — Equity Variables",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/CensusTracts_EquityVariables/FeatureServer/86"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/CensusTracts_EquityVariables/FeatureServer/86",
        "geometry_type": "Polygon",
        "native_crs": "EPSG:2278",
        "estimated_features": 375,
        "max_record_count": 2000,
        "organization": "City of San Antonio Office of Equity / CoSA GIS",
        "license": "other",
        "description": "Bexar County Census Tracts enriched with City of San Antonio Equity Atlas demographic and socioeconomic indicators.",
        "tags": ["equity", "census tracts", "demographics", "Bexar County"],
    },
    {
        "subcatalog": "transportation",
        "collection_id": "downtown-parking",
        "title": "Downtown Public Parking Facilities",
        "source_type": "arcgis_rest",
        "urls": ["https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Downtown_ParkingREV2/FeatureServer/0"],
        "source_page_url": "https://services.arcgis.com/g1fRTDLeMgspWrYp/arcgis/rest/services/Downtown_ParkingREV2/FeatureServer/0",
        "geometry_type": "Point",
        "native_crs": "EPSG:3857",
        "estimated_features": 14,
        "max_record_count": 2000,
        "organization": "City of San Antonio Center City Development & Operations / CoSA GIS",
        "license": "other",
        "description": "City-operated downtown San Antonio public parking garages and surface lots from CoSA ArcGIS Online.",
        "tags": ["parking", "downtown", "transportation"],
    },
]


def normalize_geom(raw: str | None) -> str | None:
    if not raw:
        return None
    mapping = {
        "esriGeometryPoint": "Point",
        "esriGeometryMultipoint": "MultiPoint",
        "esriGeometryPolyline": "LineString",
        "esriGeometryPolygon": "Polygon",
    }
    if raw in mapping:
        return mapping[raw]
    if raw.lower().startswith("point"):
        return "Point"
    return raw


def normalize_crs(wkid: int | str | None) -> str | None:
    if wkid is None:
        return None
    s = str(wkid)
    if s == "2278_and_4326":
        return "EPSG:2278"
    if s.startswith("EPSG:"):
        return s
    return f"EPSG:{s}"


def pick_html_page(ds: dict) -> str:
    for r in ds.get("resources", []):
        if r.get("format") == "HTML" and r.get("url"):
            return r["url"]
    return f"https://data.sanantonio.gov/dataset/{ds['slug']}"


def pick_license(ds: dict) -> str:
    lic = (ds.get("license_ckan") or "").lower()
    if "creative commons attribution" in lic or lic == "cc-by":
        return "CC-BY-4.0"
    return "other"


def is_metadata_resource(res: dict) -> bool:
    fmt = (res.get("format") or "").upper()
    name = (res.get("name") or "").lower()
    if fmt == "PDF":
        return True
    if "dictionary" in name or "data preparation" in name:
        return True
    return False


def build_plan(inventory_path: Path, output_path: Path) -> dict:
    inv = json.loads(inventory_path.read_text())
    collections: list[dict] = []
    excluded: list[dict] = []

    seen_slugs: set[str] = set()
    for ds in inv["datasets"]:
        slug = ds["slug"]
        seen_slugs.add(slug)

        if not ds.get("downloadable"):
            excluded.append({
                "slug": slug,
                "title": ds.get("title"),
                "reason": f"Non-downloadable {ds.get('dataset_kind')} ({ds.get('source_portal')}).",
            })
            continue

        if slug in EXCLUDED_DOWNLOADABLE:
            excluded.append({
                "slug": slug,
                "title": ds.get("title"),
                "reason": EXCLUDED_DOWNLOADABLE[slug],
            })
            continue

        # Special multi-resource CKAN datasets
        if slug == "service-calls":
            all_calls = next(
                r for r in ds["resources"] if "allservicecalls.csv" in (r.get("url") or "").lower()
            )
            meta_urls = [r["url"] for r in ds["resources"] if is_metadata_resource(r)]
            collections.append({
                "subcatalog": "city-services-permits",
                "collection_id": "service-calls-311",
                "title": "311 Service Calls",
                "ckan_slug": slug,
                "source_portal": ds["source_portal"],
                "source_type": "ckan_s3",
                "urls": [all_calls["url"]],
                "metadata_urls": meta_urls,
                "source_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                "geometry_type": "Point",
                "native_crs": "EPSG:2278",
                "coord_columns": {"x": "XCOORD", "y": "YCOORD", "crs": "EPSG:2278"},
                "estimated_features": all_calls.get("row_count") or 518196,
                "organization": ds.get("organization") or "311 - City Services",
                "license": pick_license(ds),
                "description": ds.get("description") or "",
                "tags": ds.get("tags") or [],
                "update_frequency": ds.get("inferred_update_frequency"),
                "data_last_edit_date": ds.get("data_last_edit_date"),
            })
            continue

        if slug == "building-permits":
            issued_urls = [
                r["url"]
                for r in ds["resources"]
                if (r.get("format") or "").upper() == "CSV"
                and "permits_issued" in (r.get("url") or "").lower()
            ]
            apps_res = next(
                r for r in ds["resources"] if "submit" in (r.get("url") or "").lower()
            )
            meta_urls = [r["url"] for r in ds["resources"] if is_metadata_resource(r)]
            issued_rows = sum(
                (r.get("row_count") or 0)
                for r in ds["resources"]
                if "permits_issued" in (r.get("url") or "").lower()
            )
            collections.append({
                "subcatalog": "city-services-permits",
                "collection_id": "building-permits",
                "title": "Building Permits Issued",
                "ckan_slug": slug,
                "source_portal": ds["source_portal"],
                "source_type": "ckan_s3_multi",
                "urls": issued_urls,
                "metadata_urls": meta_urls,
                "source_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                "geometry_type": "Point",
                "native_crs": "EPSG:2278",
                "coord_columns": {"x": "X_COORD", "y": "Y_COORD", "crs": "EPSG:2278"},
                "estimated_features": issued_rows,
                "organization": ds.get("organization") or "Development Services Department",
                "license": pick_license(ds),
                "description": ds.get("description") or "",
                "tags": ds.get("tags") or [],
                "update_frequency": ds.get("inferred_update_frequency"),
                "data_last_edit_date": ds.get("data_last_edit_date"),
            })
            collections.append({
                "subcatalog": "city-services-permits",
                "collection_id": "building-permit-applications",
                "title": "Building Permit Applications Submitted",
                "ckan_slug": slug,
                "source_portal": ds["source_portal"],
                "source_type": "ckan_s3",
                "urls": [apps_res["url"]],
                "metadata_urls": meta_urls,
                "source_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                "geometry_type": "Point",
                "native_crs": "EPSG:2278",
                "coord_columns": {"x": "X_COORD", "y": "Y_COORD", "crs": "EPSG:2278"},
                "estimated_features": apps_res.get("row_count") or 72489,
                "organization": ds.get("organization") or "Development Services Department",
                "license": pick_license(ds),
                "description": ds.get("description") or "",
                "tags": ds.get("tags") or [],
                "update_frequency": ds.get("inferred_update_frequency"),
                "data_last_edit_date": ds.get("data_last_edit_date"),
            })
            continue

        if slug == "street-light-sensor-data":
            sensor_groups = [
                ("air-quality", "Air Quality", "air quality", "airquality"),
                ("flood", "Flood & Water Level", "flood", "flood"),
                ("sound-level", "Ambient Sound Level", "sound level", "soundlevel"),
                ("weather", "Weather", "weather", "weather"),
            ]
            for suffix, label, name_match, dict_match in sensor_groups:
                csv_res = [
                    r
                    for r in ds["resources"]
                    if (r.get("format") or "").upper() == "CSV"
                    and name_match in (r.get("name") or "").lower()
                ]
                dict_res = [
                    r["url"]
                    for r in ds["resources"]
                    if is_metadata_resource(r) and dict_match in (r.get("url") or "").lower()
                ]
                collections.append({
                    "subcatalog": "infrastructure-utilities",
                    "collection_id": f"smart-streetlights-{suffix}",
                    "title": f"SmartSA Street Light Sensors — {label}",
                    "ckan_slug": slug,
                    "source_portal": ds["source_portal"],
                    "source_type": "ckan_datastore",
                    "urls": [r["url"] for r in csv_res],
                    "resource_names": [r["name"] for r in csv_res],
                    "metadata_urls": dict_res,
                    "source_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                    "geometry_type": "Point",
                    "native_crs": "EPSG:4326",
                    "coord_columns": {"x": "LONG", "y": "LAT", "crs": "EPSG:4326"},
                    "estimated_features": sum((r.get("row_count") or 0) for r in csv_res),
                    "organization": ds.get("organization") or "SmartSA",
                    "license": pick_license(ds),
                    "description": ds.get("description") or "",
                    "tags": ds.get("tags") or [],
                    "update_frequency": ds.get("inferred_update_frequency"),
                    "data_last_edit_date": ds.get("data_last_edit_date"),
                })
            continue

        if slug not in SLUG_MAP:
            raise ValueError(f"Unmapped downloadable dataset slug: {slug}")

        subcat, coll_id, title = SLUG_MAP[slug]
        geo = ds.get("geospatial") or {}
        tab = ds.get("tabular") or {}
        portal = ds["source_portal"]

        if portal in ("arcgis_hub_gis", "arcgis_hub_covid"):
            layer_url = geo.get("arcgis_layer_url")
            if not layer_url:
                raise ValueError(f"Missing arcgis_layer_url for {slug}")
            collections.append({
                "subcatalog": subcat,
                "collection_id": coll_id,
                "title": title,
                "ckan_slug": slug,
                "source_portal": portal,
                "source_type": "arcgis_rest",
                "urls": [layer_url],
                "metadata_urls": [],
                "source_page_url": pick_html_page(ds),
                "ckan_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                "geometry_type": normalize_geom(geo.get("geometry_type")),
                "native_crs": normalize_crs(geo.get("crs_wkid")),
                "estimated_features": geo.get("feature_count") or tab.get("total_rows") or 0,
                "max_record_count": geo.get("max_record_count") or 1000,
                "organization": ds.get("organization") or "City of San Antonio GIS",
                "license": pick_license(ds),
                "description": ds.get("description") or "",
                "tags": ds.get("tags") or [],
                "update_frequency": ds.get("inferred_update_frequency"),
                "data_last_edit_date": ds.get("data_last_edit_date"),
            })
        else:
            data_res = [
                r
                for r in ds.get("resources", [])
                if not is_metadata_resource(r)
                and (r.get("format") or "").upper() in ("CSV", "XLSX", "XLS")
            ]
            meta_urls = [r["url"] for r in ds.get("resources", []) if is_metadata_resource(r)]
            if not data_res:
                raise ValueError(f"No data resources found for native CKAN dataset {slug}")
            src_type = "ckan_s3_multi" if len(data_res) > 1 else "ckan_s3"
            coord_cols = None
            geom_type = None
            native_crs = None
            if slug == "preliminary-plan-reviews":
                geom_type = "Point"
                native_crs = "EPSG:2278"
                coord_cols = {
                    "x": "X-Coordinate",
                    "y": "Y-Coordinate",
                    "crs": "EPSG:2278",
                    "fallback_lon": "Long",
                    "fallback_lat": "Lat",
                }
            collections.append({
                "subcatalog": subcat,
                "collection_id": coll_id,
                "title": title,
                "ckan_slug": slug,
                "source_portal": portal,
                "source_type": src_type,
                "urls": [r["url"] for r in data_res],
                "resource_names": [r.get("name") for r in data_res],
                "metadata_urls": meta_urls,
                "source_page_url": f"https://data.sanantonio.gov/dataset/{slug}",
                "geometry_type": geom_type,
                "native_crs": native_crs,
                "coord_columns": coord_cols,
                "geo_join_columns": geo.get("geo_join_columns") or [],
                "estimated_features": sum((r.get("row_count") or 0) for r in data_res)
                or tab.get("total_rows")
                or 0,
                "organization": ds.get("organization") or "City of San Antonio",
                "license": pick_license(ds),
                "description": ds.get("description") or "",
                "tags": ds.get("tags") or [],
                "update_frequency": ds.get("inferred_update_frequency"),
                "data_last_edit_date": ds.get("data_last_edit_date"),
            })

    # Add 8 bonus uncataloged CoSA AGOL civic layers
    for bonus in BONUS_AGOL:
        entry = {
            **bonus,
            "ckan_slug": None,
            "source_portal": "arcgis_agol_bonus",
            "metadata_urls": [],
            "update_frequency": None,
            "data_last_edit_date": None,
        }
        collections.append(entry)

    # Record BCAD_Parcels and Neighborhood_Boundaries explicit exclusions
    excluded.append({
        "slug": "BCAD_Parcels",
        "title": "BCAD Parcels (Uncataloged AGOL)",
        "reason": "Skipped per size cap: 728,673 polygons (>500,000 polygon threshold).",
    })
    excluded.append({
        "slug": "Neighborhood_Boundaries",
        "title": "Neighborhood Boundaries (Uncataloged AGOL)",
        "reason": "Only 9 polygons (I-37/Downtown project area, not citywide); citywide coverage is provided by neighborhood-associations (326 polygons).",
    })

    # Sanity checks: unique collection_ids, valid subcatalogs, every inventory dataset accounted for
    coll_ids = [c["collection_id"] for c in collections]
    assert len(coll_ids) == len(set(coll_ids)), "Duplicate collection_id detected!"
    for c in collections:
        assert c["subcatalog"] in SUBCATALOGS, f"Unknown subcatalog: {c['subcatalog']}"

    counts_by_subcat = {
        sub: sum(1 for c in collections if c["subcatalog"] == sub) for sub in SUBCATALOGS
    }
    counts_by_type: dict[str, int] = {}
    for c in collections:
        counts_by_type[c["source_type"]] = counts_by_type.get(c["source_type"], 0) + 1

    plan = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "target": {
            "id": "210maps",
            "public_base": "https://data.source.coop/isaaccorley/210maps",
            "hosting_url": "https://source.coop/isaaccorley/210maps",
            "browser_url": "https://210maps.com/",
            "vcs_url": "https://github.com/isaaccorley/210maps-catalog",
            "issues_url": "https://github.com/isaaccorley/210maps-catalog/issues",
        },
        "summary": {
            "total_collections": len(collections),
            "total_excluded": len(excluded),
            "by_subcatalog": counts_by_subcat,
            "by_source_type": counts_by_type,
            "spatial_collections": sum(1 for c in collections if c.get("geometry_type")),
            "tabular_collections": sum(1 for c in collections if not c.get("geometry_type")),
        },
        "subcatalogs": SUBCATALOGS,
        "collections": sorted(collections, key=lambda c: (c["subcatalog"], c["collection_id"])),
        "excluded": excluded,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(plan, indent=2) + "\n")
    return plan


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate catalog_plan.json from sa_inventory.json.")
    parser.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    plan = build_plan(args.inventory, args.output)
    print(json.dumps(plan["summary"], indent=2))


if __name__ == "__main__":
    main()
