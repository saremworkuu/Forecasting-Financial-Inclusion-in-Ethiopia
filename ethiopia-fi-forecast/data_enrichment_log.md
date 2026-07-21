# Data Enrichment Log (Task 1)

## Scope
This log documents records added to enrich Ethiopia financial inclusion forecasting inputs.

## Source and metadata policy
Each new row in [data/raw/ethiopia_fi_unified_data.csv](data/raw/ethiopia_fi_unified_data.csv) contains:
- `source_url`
- `original_text`
- `confidence`
- `collected_by`
- `collection_date`
- `notes`

## What was added

### 1) Observation records added
- Added access anchors for 2011, 2014, 2017, 2021, 2024 (`ACC_OWNERSHIP`).
- Added usage anchors for 2011, 2014, 2017, 2021, 2024 (`USG_DIGITAL_PAYMENT`).
- Added mobile money ownership series and wage-use indicator (`ACC_MM_ACCOUNT`, `USG_WAGES_ACCOUNT`).
- Added operator and ecosystem indicators useful for forecasting:
  - Telebirr users (`OPS_TELBIRR_USERS`)
  - M-Pesa users (`OPS_MPESA_USERS`)
  - P2P-to-ATM ratio (`USG_P2P_ATM_RATIO`)
  - 4G coverage, mobile internet usage, agent density, QR acceptance, Fayda enrollments

### 2) Event records added
- Added policy, market entry, product launch, and infrastructure milestones:
  - `NFIS2_LAUNCH`
  - `TELEBIRR_LAUNCH`
  - `SAFARICOM_ENTRY`
  - `MPESA_LAUNCH`
  - `P2P_INTEROP_2024`
  - and related enabling events

### 3) Impact links added
- Added explicit event-to-indicator links with lag and magnitude assumptions for:
  - Access indicators (`ACC_OWNERSHIP`)
  - Usage indicators (`USG_DIGITAL_PAYMENT`, `ACC_MM_ACCOUNT`)
  - Enabler indicators (`ENB_4G_COVERAGE`, `ENB_MOBILE_INTERNET`)

### 4) Target records added
- Added policy benchmarks for 2025 and 2027:
  - `TGT_ACC_OWNERSHIP`
  - `TGT_USG_DIGITAL_PAYMENT`

## Confidence and limitations
- `high`: direct challenge anchors and explicit public figures.
- `medium`: plausible values supported by reputable sources but requiring harmonization.
- `low`: proxy or interpolation values used to reduce sparsity; these should be replaced with verified panel data in future iterations.

## Reproducibility
Run the Task 1 pipeline:

```bash
python src/task1_pipeline.py
```

This writes:
- [data/processed/ethiopia_fi_unified_data_enriched.csv](data/processed/ethiopia_fi_unified_data_enriched.csv)
- [data/processed/observations_events_targets.csv](data/processed/observations_events_targets.csv)
- [data/processed/impact_links.csv](data/processed/impact_links.csv)
