# TxDOT National Bridge Inventory (SNBI) — Bexar County

**[Open in data browser](https://210maps.com/#/transportation/txdot-bridges/collection.json) · [Hosting repository](https://source.coop/isaaccorley/210maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS unit conventions, schema notes, and runnable DuckDB recipes.

## Overview

TxDOT Specifications for the National Bridge Inventory (SNBI) highway and roadway bridge locations across Bexar County, including facility carried, feature crossed, year built, structure dimensions, and bridge inspection condition ratings.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

<!-- claim-check: SELECT 'empty_dataset' AS failure WHERE (SELECT count(*) FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet')) = 0 -->

## Quick Start

Query the published GeoParquet directly over HTTP range requests with DuckDB:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet');
```

### Spatial Join with City Council Districts

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT c.District, c.Name, count(*) AS feature_count
FROM read_parquet('https://data.source.coop/isaaccorley/210maps/transportation/txdot-bridges/txdot-bridges.parquet') d
JOIN read_parquet('https://data.source.coop/isaaccorley/210maps/boundaries/council-districts/council-districts.parquet') c
  ON ST_Intersects(d.geometry, c.geometry)
GROUP BY c.District, c.Name
ORDER BY c.District;
```

## Schema

| Column | Type | Description |
| --- | --- | --- |
| `OBJECTID` | `integer` | ArcGIS internal sequential object identifier. |
| `ID01_BRDG_NBR` | `string` | Upstream field `ID01_BRDG_NBR` (`VARCHAR`); no separate upstream field definition published. |
| `ID02_BRDG_NM` | `string` | Upstream field `ID02_BRDG_NM` (`VARCHAR`); no separate upstream field definition published. |
| `ID03_PREV_BRDG_NBR` | `string` | Upstream field `ID03_PREV_BRDG_NBR` (`VARCHAR`); no separate upstream field definition published. |
| `FACLTY_CARRD_BY_STRUC` | `string` | Upstream field `FACLTY_CARRD_BY_STRUC` (`VARCHAR`); no separate upstream field definition published. |
| `FEAT_CROSSED` | `string` | Upstream field `FEAT_CROSSED` (`VARCHAR`); no separate upstream field definition published. |
| `BRDG_DESC` | `string` | Upstream field `BRDG_DESC` (`VARCHAR`); no separate upstream field definition published. |
| `TXDOT_CNTY_CD` | `string` | Upstream field `TXDOT_CNTY_CD` (`VARCHAR`); no separate upstream field definition published. |
| `TXDOT_CNTY_DESC` | `string` | Upstream field `TXDOT_CNTY_DESC` (`VARCHAR`); no separate upstream field definition published. |
| `L03_PLC_CD` | `string` | Upstream field `L03_PLC_CD` (`VARCHAR`); no separate upstream field definition published. |
| `L04_HWY_AGCY_DIST_CD` | `string` | Upstream field `L04_HWY_AGCY_DIST_CD` (`VARCHAR`); no separate upstream field definition published. |
| `L04_HWY_AGCY_DIST_DESC` | `string` | Upstream field `L04_HWY_AGCY_DIST_DESC` (`VARCHAR`); no separate upstream field definition published. |
| `L07_BRDR_BRDG_NBR` | `string` | Upstream field `L07_BRDR_BRDG_NBR` (`VARCHAR`); no separate upstream field definition published. |
| `L08_BRDR_BRDG_STATE_CTRY_CD` | `integer` | Upstream field `L08_BRDR_BRDG_STATE_CTRY_CD` (`INTEGER`); no separate upstream field definition published. |
| `L09_BRDR_BRDG_INSP_RSPNBL_CD` | `string` | Upstream field `L09_BRDR_BRDG_INSP_RSPNBL_CD` (`VARCHAR`); no separate upstream field definition published. |
| `L10_BRDR_BRDG_DSGNAT_LD_ST_CD` | `string` | Upstream field `L10_BRDR_BRDG_DSGNAT_LD_ST_CD` (`VARCHAR`); no separate upstream field definition published. |
| `L11_BRDG_LOCN` | `string` | Upstream field `L11_BRDG_LOCN` (`VARCHAR`); no separate upstream field definition published. |
| `L12_MPO_CD` | `string` | Upstream field `L12_MPO_CD` (`VARCHAR`); no separate upstream field definition published. |
| `L12_MPO_DESC` | `string` | Upstream field `L12_MPO_DESC` (`VARCHAR`); no separate upstream field definition published. |
| `CSJ_WHEN_BLT` | `string` | Upstream field `CSJ_WHEN_BLT` (`VARCHAR`); no separate upstream field definition published. |
| `CL01_OWNR_CD` | `string` | Upstream field `CL01_OWNR_CD` (`VARCHAR`); no separate upstream field definition published. |
| `CL02_MAINT_RSPNBL_CD` | `string` | Upstream field `CL02_MAINT_RSPNBL_CD` (`VARCHAR`); no separate upstream field definition published. |
| `MAINT_SECT_NBR` | `string` | Upstream field `MAINT_SECT_NBR` (`VARCHAR`); no separate upstream field definition published. |
| `CL03_FED_TRIBAL_LND_ACCESS_CD` | `string` | Upstream field `CL03_FED_TRIBAL_LND_ACCESS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `CL04_HIST_SIG_CD` | `string` | Upstream field `CL04_HIST_SIG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `CL05_TOLL_CD` | `string` | Upstream field `CL05_TOLL_CD` (`VARCHAR`); no separate upstream field definition published. |
| `CL06_EMRG_EVAC_DSGNAT_CD` | `string` | Upstream field `CL06_EMRG_EVAC_DSGNAT_CD` (`VARCHAR`); no separate upstream field definition published. |
| `LAND_LOCKED` | `string` | Upstream field `LAND_LOCKED` (`VARCHAR`); no separate upstream field definition published. |
| `SYS_DSGNAT_CD` | `string` | Upstream field `SYS_DSGNAT_CD` (`VARCHAR`); no separate upstream field definition published. |
| `PS011_LD_POST_STAT_STRUC_CD` | `string` | Upstream field `PS011_LD_POST_STAT_STRUC_CD` (`VARCHAR`); no separate upstream field definition published. |
| `PS012_LD_POST_STAT_RSTRNCN_CD` | `string` | Upstream field `PS012_LD_POST_STAT_RSTRNCN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `PS01_LD_POST_STAT_CURR_CD` | `string` | Upstream field `PS01_LD_POST_STAT_CURR_CD` (`VARCHAR`); no separate upstream field definition published. |
| `PS02_POST_STAT_CHNG_DT` | `integer` | Upstream field `PS02_POST_STAT_CHNG_DT` (`BIGINT`); no separate upstream field definition published. |
| `RH01_BRDG_RLG_CD` | `string` | Upstream field `RH01_BRDG_RLG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `RH02_TRNS_CD` | `string` | Upstream field `RH02_TRNS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `G01_NBIS_BRDG_LNGTH` | `double` | Upstream field `G01_NBIS_BRDG_LNGTH` (`DOUBLE`); no separate upstream field definition published. |
| `G02_TOT_BRDG_LNGTH` | `double` | Upstream field `G02_TOT_BRDG_LNGTH` (`DOUBLE`); no separate upstream field definition published. |
| `G03_MAX_SPAN_LNGTH` | `double` | Upstream field `G03_MAX_SPAN_LNGTH` (`DOUBLE`); no separate upstream field definition published. |
| `G04_MIN_SPAN_LNGTH` | `double` | Upstream field `G04_MIN_SPAN_LNGTH` (`DOUBLE`); no separate upstream field definition published. |
| `G05_BRDG_WDTH_OUT_OUT` | `double` | Upstream field `G05_BRDG_WDTH_OUT_OUT` (`DOUBLE`); no separate upstream field definition published. |
| `G06_BRDG_WDTH_CURB_CURB` | `double` | Upstream field `G06_BRDG_WDTH_CURB_CURB` (`DOUBLE`); no separate upstream field definition published. |
| `G07_LT_CURB_SDWALK_WDTH` | `double` | Upstream field `G07_LT_CURB_SDWALK_WDTH` (`DOUBLE`); no separate upstream field definition published. |
| `G08_RT_CURB_SDWALK_WDTH` | `double` | Upstream field `G08_RT_CURB_SDWALK_WDTH` (`DOUBLE`); no separate upstream field definition published. |
| `G09_APRCH_RDWAY_WIDTH` | `double` | Upstream field `G09_APRCH_RDWAY_WIDTH` (`DOUBLE`); no separate upstream field definition published. |
| `G10_BRDG_MDN` | `string` | Upstream field `G10_BRDG_MDN` (`VARCHAR`); no separate upstream field definition published. |
| `G11_SKEW` | `double` | Upstream field `G11_SKEW` (`DOUBLE`); no separate upstream field definition published. |
| `G12_CURVED_BRDG_CD` | `string` | Upstream field `G12_CURVED_BRDG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `G13_MAX_BRDG_HGHT` | `double` | Upstream field `G13_MAX_BRDG_HGHT` (`DOUBLE`); no separate upstream field definition published. |
| `G14_SIDEHILL_BRDG_CD` | `string` | Upstream field `G14_SIDEHILL_BRDG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `G15_IRREG_DECK_AREA` | `double` | Upstream field `G15_IRREG_DECK_AREA` (`DOUBLE`); no separate upstream field definition published. |
| `G16_CALC_DECK_AREA` | `double` | Upstream field `G16_CALC_DECK_AREA` (`DOUBLE`); no separate upstream field definition published. |
| `LR01_DESGN_LD_CD` | `string` | Upstream field `LR01_DESGN_LD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `LR02_DESGN_MTHD_CD` | `string` | Upstream field `LR02_DESGN_MTHD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `LR03_LD_RTNG_DT` | `double` | Upstream field `LR03_LD_RTNG_DT` (`DOUBLE`); no separate upstream field definition published. |
| `LR04_LD_RTNG_MTHD_CD` | `string` | Upstream field `LR04_LD_RTNG_MTHD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `LR05_INV_LD_RTNG_FCTR` | `double` | Upstream field `LR05_INV_LD_RTNG_FCTR` (`DOUBLE`); no separate upstream field definition published. |
| `LR06_OPRTG_LD_RTNG_FCTR` | `double` | Upstream field `LR06_OPRTG_LD_RTNG_FCTR` (`DOUBLE`); no separate upstream field definition published. |
| `LR07_CTRL_LEGL_LD_FCTR` | `double` | Upstream field `LR07_CTRL_LEGL_LD_FCTR` (`DOUBLE`); no separate upstream field definition published. |
| `LR08_RTN_PRMT_LDS_CD` | `string` | Upstream field `LR08_RTN_PRMT_LDS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `IR01_NTSM_INSP_RQRD_CD` | `string` | Upstream field `IR01_NTSM_INSP_RQRD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `IR02_FATIGUE_DTLS_CD` | `string` | Upstream field `IR02_FATIGUE_DTLS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `IR03_UW_INSP_RQRD_CD` | `string` | Upstream field `IR03_UW_INSP_RQRD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `IR04_CMPLX_FEAT_CD` | `string` | Upstream field `IR04_CMPLX_FEAT_CD` (`VARCHAR`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_INIT` | `double` | Upstream field `IE02_INSP_BEGIN_DT_INIT` (`DOUBLE`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_INIT` | `double` | Upstream field `IE03_INSP_CMPLT_DT_INIT` (`DOUBLE`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_INIT` | `double` | Upstream field `IE05_INSP_INTVL_INIT` (`DOUBLE`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_INIT` | `double` | Upstream field `IE06_INSP_DUE_DT_INIT` (`DOUBLE`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_RTN` | `double` | Upstream field `IE02_INSP_BEGIN_DT_RTN` (`DOUBLE`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_RTN` | `double` | Upstream field `IE03_INSP_CMPLT_DT_RTN` (`DOUBLE`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_RTN` | `integer` | Upstream field `IE05_INSP_INTVL_RTN` (`BIGINT`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_RTN` | `integer` | Upstream field `IE06_INSP_DUE_DT_RTN` (`BIGINT`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_UW` | `double` | Upstream field `IE02_INSP_BEGIN_DT_UW` (`DOUBLE`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_UW` | `double` | Upstream field `IE03_INSP_CMPLT_DT_UW` (`DOUBLE`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_UW` | `double` | Upstream field `IE05_INSP_INTVL_UW` (`DOUBLE`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_UW` | `double` | Upstream field `IE06_INSP_DUE_DT_UW` (`DOUBLE`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_NSTM` | `double` | Upstream field `IE02_INSP_BEGIN_DT_NSTM` (`DOUBLE`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_NSTM` | `double` | Upstream field `IE03_INSP_CMPLT_DT_NSTM` (`DOUBLE`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_NSTM` | `double` | Upstream field `IE05_INSP_INTVL_NSTM` (`DOUBLE`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_NSTM` | `double` | Upstream field `IE06_INSP_DUE_DT_NSTM` (`DOUBLE`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_SVC` | `integer` | Upstream field `IE02_INSP_BEGIN_DT_SVC` (`INTEGER`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_SVC` | `integer` | Upstream field `IE03_INSP_CMPLT_DT_SVC` (`INTEGER`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_SVC` | `integer` | Upstream field `IE05_INSP_INTVL_SVC` (`INTEGER`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_SVC` | `integer` | Upstream field `IE06_INSP_DUE_DT_SVC` (`INTEGER`); no separate upstream field definition published. |
| `IE02_INSP_BEGIN_DT_SCOUR_MNTR` | `integer` | Upstream field `IE02_INSP_BEGIN_DT_SCOUR_MNTR` (`INTEGER`); no separate upstream field definition published. |
| `IE03_INSP_CMPLT_DT_SCOUR_MNTR` | `integer` | Upstream field `IE03_INSP_CMPLT_DT_SCOUR_MNTR` (`INTEGER`); no separate upstream field definition published. |
| `IE05_INSP_INTVL_SCOUR_MNTR` | `double` | Upstream field `IE05_INSP_INTVL_SCOUR_MNTR` (`DOUBLE`); no separate upstream field definition published. |
| `IE06_INSP_DUE_DT_SCOUR_MNTR` | `integer` | Upstream field `IE06_INSP_DUE_DT_SCOUR_MNTR` (`INTEGER`); no separate upstream field definition published. |
| `C01_DECK_COND_RTNG_CD` | `string` | Upstream field `C01_DECK_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C02_SUPRSTRUC_COND_RTNG_CD` | `string` | Upstream field `C02_SUPRSTRUC_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C03_SUBSTRUC_COND_RTNG_CD` | `string` | Upstream field `C03_SUBSTRUC_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C04_CULV_COND_RTNG_CD` | `string` | Upstream field `C04_CULV_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C05_RLG_COND_RTNG_CD` | `string` | Upstream field `C05_RLG_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C06_RLG_TRANS_COND_RTNG_CD` | `string` | Upstream field `C06_RLG_TRANS_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C07_BEARING_COND_RTNG_CD` | `string` | Upstream field `C07_BEARING_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C08_JOINT_COND_RTNG_CD` | `string` | Upstream field `C08_JOINT_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C09_CHNL_COND_RTNG_CD` | `string` | Upstream field `C09_CHNL_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C10_CHNL_PROT_COND_RTNG_CD` | `string` | Upstream field `C10_CHNL_PROT_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C11_SCOUR_COND_RTNG_CD` | `string` | Upstream field `C11_SCOUR_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C12_BRDG_COND_CLASS_CD` | `string` | Upstream field `C12_BRDG_COND_CLASS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C13_LWST_COND_RTNG_CD` | `string` | Upstream field `C13_LWST_COND_RTNG_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C14_NSTM_INSP_COND_CD` | `string` | Upstream field `C14_NSTM_INSP_COND_CD` (`VARCHAR`); no separate upstream field definition published. |
| `C15_UW_INSP_COND_CD` | `string` | Upstream field `C15_UW_INSP_COND_CD` (`VARCHAR`); no separate upstream field definition published. |
| `RDWY_APRCH_COND_RTNG` | `string` | Upstream field `RDWY_APRCH_COND_RTNG` (`VARCHAR`); no separate upstream field definition published. |
| `F011_FEAT_TYP_SLCTN_CD` | `string` | Upstream field `F011_FEAT_TYP_SLCTN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `F01_FEAT_TYP` | `string` | Upstream field `F01_FEAT_TYP` (`VARCHAR`); no separate upstream field definition published. |
| `F02_FEAT_LOC_CD` | `string` | Upstream field `F02_FEAT_LOC_CD` (`VARCHAR`); no separate upstream field definition published. |
| `F03_FEAT_NM` | `string` | Upstream field `F03_FEAT_NM` (`VARCHAR`); no separate upstream field definition published. |
| `H01_FUNCL_CLASS_CD` | `string` | Upstream field `H01_FUNCL_CLASS_CD` (`VARCHAR`); no separate upstream field definition published. |
| `H02_URB_CD` | `string` | Upstream field `H02_URB_CD` (`VARCHAR`); no separate upstream field definition published. |
| `H03_NHS_DSGNAT_CD` | `string` | Upstream field `H03_NHS_DSGNAT_CD` (`VARCHAR`); no separate upstream field definition published. |
| `H04_NATL_HWY_FRGHT_NTWK_CD` | `string` | Upstream field `H04_NATL_HWY_FRGHT_NTWK_CD` (`VARCHAR`); no separate upstream field definition published. |
| `H05_STRAHNET_DSGNAT_CD` | `string` | Upstream field `H05_STRAHNET_DSGNAT_CD` (`VARCHAR`); no separate upstream field definition published. |
| `H06_LRS_RTE_ID` | `string` | Upstream field `H06_LRS_RTE_ID` (`VARCHAR`); no separate upstream field definition published. |
| `H07_LRS_MILE_PNT` | `double` | Upstream field `H07_LRS_MILE_PNT` (`DOUBLE`); no separate upstream field definition published. |
| `H08_LN_ON_HWY` | `double` | Upstream field `H08_LN_ON_HWY` (`DOUBLE`); no separate upstream field definition published. |
| `H09_AADT` | `double` | Upstream field `H09_AADT` (`DOUBLE`); no separate upstream field definition published. |
| `H10_AADTT` | `double` | Upstream field `H10_AADTT` (`DOUBLE`); no separate upstream field definition published. |
| `H11_YR_OF_AADT` | `double` | Upstream field `H11_YR_OF_AADT` (`DOUBLE`); no separate upstream field definition published. |
| `H12_HWY_MAX_USBL_VERT_CLRNC` | `double` | Upstream field `H12_HWY_MAX_USBL_VERT_CLRNC` (`DOUBLE`); no separate upstream field definition published. |
| `H13_HWY_MIN_VERT_CLRNC` | `double` | Upstream field `H13_HWY_MIN_VERT_CLRNC` (`DOUBLE`); no separate upstream field definition published. |
| `H14_HWY_MIN_HRZNTL_CLRNC_LT` | `double` | Upstream field `H14_HWY_MIN_HRZNTL_CLRNC_LT` (`DOUBLE`); no separate upstream field definition published. |
| `H15_HWY_MIN_HRZNTL_CLRNC_RT` | `double` | Upstream field `H15_HWY_MIN_HRZNTL_CLRNC_RT` (`DOUBLE`); no separate upstream field definition published. |
| `H16_HWY_MAX_USBL_SRFC_WDTH` | `double` | Upstream field `H16_HWY_MAX_USBL_SRFC_WDTH` (`DOUBLE`); no separate upstream field definition published. |
| `H17_BYPASS_DETOUR_LNGTH` | `double` | Upstream field `H17_BYPASS_DETOUR_LNGTH` (`DOUBLE`); no separate upstream field definition published. |
| `H18_XING_BRDG_NBR` | `string` | Upstream field `H18_XING_BRDG_NBR` (`VARCHAR`); no separate upstream field definition published. |
| `MIN_VERT_CLRNC` | `integer` | Upstream field `MIN_VERT_CLRNC` (`INTEGER`); no separate upstream field definition published. |
| `HAS_NAVIGBL_WATRWY` | `integer` | Upstream field `HAS_NAVIGBL_WATRWY` (`INTEGER`); no separate upstream field definition published. |
| `AP01_APRCH_RDWAY_ALGN_CD` | `string` | Upstream field `AP01_APRCH_RDWAY_ALGN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `AP02_OVRTOP_LIKELIHOOD_CD` | `string` | Upstream field `AP02_OVRTOP_LIKELIHOOD_CD` (`VARCHAR`); no separate upstream field definition published. |
| `AP03_SCOUR_VULN_CD` | `string` | Upstream field `AP03_SCOUR_VULN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `AP04_SCOUR_PLAN_ACTN_CD` | `string` | Upstream field `AP04_SCOUR_PLAN_ACTN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `AP05_SEISMIC_VULN_CD` | `string` | Upstream field `AP05_SEISMIC_VULN_CD` (`VARCHAR`); no separate upstream field definition published. |
| `W01_YR_BLT` | `double` | Upstream field `W01_YR_BLT` (`DOUBLE`); no separate upstream field definition published. |
| `L05_LAT_DD` | `string` | Upstream field `L05_LAT_DD` (`VARCHAR`); no separate upstream field definition published. |
| `L06_LONG_DD` | `string` | Upstream field `L06_LONG_DD` (`VARCHAR`); no separate upstream field definition published. |
| `GOOGLE_MAPS` | `string` | Upstream field `GOOGLE_MAPS` (`VARCHAR`); no separate upstream field definition published. |
| `geometry` | `string` | Feature geometry (POINT) stored in native CRS `EPSG:4326`. |
| `bbox` | `double` | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Suggested Uses

- Mapping bridge age, deck/superstructure/substructure condition ratings, and creek or highway crossings across Bexar County.
- Overlaying bridge locations with FEMA floodplains, drainage channels, and TxDOT traffic counts.

## Application Limitations & Inappropriate Uses

- Bridge inspection ratings reflect the most recent TxDOT SNBI inspection cycle and should not replace official engineering load postings.

## Known Biases, Caveats & Data Preparation

- Filtered to Bexar County (`TXDOT_CNTY_DESC = 'BEXAR'`) from TxDOT's statewide `TxDOT_Bridges_SNBI` FeatureServer and stored in WGS84 (`EPSG:4326`).

## Official References & Provenance

- **Authoritative source page:** [https://gis-txdot.opendata.arcgis.com/datasets/8eed197947bd4936aff4eab4eda9d55e_0](https://gis-txdot.opendata.arcgis.com/datasets/8eed197947bd4936aff4eab4eda9d55e_0)
- **Producer:** [Texas Department of Transportation (TxDOT)](https://gis-txdot.opendata.arcgis.com/)
- **License / Terms:** `other` ([TxDOT Open Data Portal Terms](https://gis-txdot.opendata.arcgis.com/))
