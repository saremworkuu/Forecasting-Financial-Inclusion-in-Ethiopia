"""Task 1 data loading, normalization, enrichment, and export pipeline."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

UNIFIED_PATH = RAW_DIR / "ethiopia_fi_unified_data.csv"
REFERENCE_PATH = RAW_DIR / "reference_codes.csv"

REQUIRED_COLUMNS = [
    "id",
    "parent_id",
    "record_type",
    "pillar",
    "category",
    "indicator",
    "indicator_code",
    "related_indicator",
    "value_numeric",
    "value_text",
    "unit",
    "observation_date",
    "event_date",
    "impact_direction",
    "impact_magnitude",
    "lag_months",
    "source_name",
    "source_url",
    "source_type",
    "confidence",
    "evidence_basis",
    "original_text",
    "collected_by",
    "collection_date",
    "notes",
]


def load_inputs() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load raw unified records and reference codes.

    The starter unified file may be tab-delimited even with .csv extension,
    so delimiter detection is automatic.
    """
    unified = pd.read_csv(UNIFIED_PATH, sep=None, engine="python")
    reference = pd.read_csv(REFERENCE_PATH)
    return unified, reference


def normalize_unified(raw: pd.DataFrame) -> pd.DataFrame:
    """Map starter schema columns into the project unified schema."""
    mapped = pd.DataFrame(
        {
            "id": raw.get("record_id", ""),
            "parent_id": "",
            "record_type": raw.get("record_type", "").astype(str).str.strip().str.lower(),
            "pillar": raw.get("pillar", "").astype(str).str.strip().str.lower(),
            "category": raw.get("category", "").astype(str).str.strip().str.lower(),
            "indicator": raw.get("indicator", ""),
            "indicator_code": raw.get("indicator_code", ""),
            "related_indicator": raw.get("related_indicator", ""),
            "value_numeric": pd.to_numeric(raw.get("value_numeric"), errors="coerce"),
            "value_text": raw.get("value_text", ""),
            "unit": raw.get("unit", "").astype(str).str.strip().str.lower(),
            "observation_date": raw.get("observation_date", ""),
            "event_date": "",
            "impact_direction": raw.get("impact_direction", "").astype(str).str.strip().str.lower(),
            "impact_magnitude": pd.to_numeric(raw.get("impact_magnitude"), errors="coerce"),
            "lag_months": pd.to_numeric(raw.get("lag_months"), errors="coerce"),
            "source_name": raw.get("source_name", ""),
            "source_url": raw.get("source_url", ""),
            "source_type": raw.get("source_type", "").astype(str).str.strip().str.lower(),
            "confidence": raw.get("confidence", "").astype(str).str.strip().str.lower(),
            "evidence_basis": raw.get("evidence_basis", ""),
            "original_text": raw.get("original_text", ""),
            "collected_by": raw.get("collected_by", ""),
            "collection_date": raw.get("collection_date", ""),
            "notes": raw.get("notes", ""),
        }
    )

    mapped.loc[mapped["record_type"] == "event", "event_date"] = mapped.loc[
        mapped["record_type"] == "event", "observation_date"
    ]

    # Standardize common abbreviated units.
    mapped["unit"] = (
        mapped["unit"]
        .replace({"%": "percent", "pp": "percentage_points", "etb": "etb", "people": "count", "users": "count"})
        .fillna("")
    )
    return mapped


def build_impact_links() -> pd.DataFrame:
    """Create impact links connecting events to indicators with lag assumptions."""
    links = [
        ("LNK_0001", "EVT_0001", "usage", "impact_link", "Telebirr launch effect on mobile money account ownership", "IMPACT_TELEBIRR_MM", "ACC_MM_ACCOUNT", "positive", 2.1, 6, "high", "Operator growth and comparable East Africa wallet launches"),
        ("LNK_0002", "EVT_0001", "usage", "impact_link", "Telebirr launch effect on digital payment usage", "IMPACT_TELEBIRR_DPAY", "USG_P2P_COUNT", "positive", 1.6, 6, "medium", "Transaction growth accelerated after launch"),
        ("LNK_0003", "EVT_0002", "enabler", "impact_link", "Safaricom entry effect on mobile penetration", "IMPACT_SAF_ENTRY_MOBILE", "ACC_MOBILE_PEN", "positive", 1.0, 12, "medium", "Competition tends to improve penetration"),
        ("LNK_0004", "EVT_0002", "usage", "impact_link", "Safaricom entry effect on digital usage", "IMPACT_SAF_ENTRY_USAGE", "USG_P2P_COUNT", "positive", 0.9, 12, "low", "Indirect effect through network and affordability"),
        ("LNK_0005", "EVT_0003", "usage", "impact_link", "M-Pesa launch effect on registered users", "IMPACT_MPESA_USERS", "USG_MPESA_USERS", "positive", 2.4, 4, "high", "Observed rapid user uptake after launch"),
        ("LNK_0006", "EVT_0003", "usage", "impact_link", "M-Pesa launch effect on activity rate", "IMPACT_MPESA_ACTIVE", "USG_ACTIVE_RATE", "positive", 1.2, 8, "medium", "Comparable activity-conversion evidence"),
        ("LNK_0007", "EVT_0004", "access", "impact_link", "Fayda rollout effect on account onboarding", "IMPACT_FAYDA_ACC", "ACC_OWNERSHIP", "positive", 0.9, 12, "medium", "Digital ID lowers KYC friction"),
        ("LNK_0008", "EVT_0004", "usage", "impact_link", "Fayda rollout effect on wallet onboarding", "IMPACT_FAYDA_MM", "ACC_MM_ACCOUNT", "positive", 0.7, 12, "medium", "Digital ID supports easier wallet registration"),
        ("LNK_0009", "EVT_0005", "usage", "impact_link", "FX reform short-term friction on digital use", "IMPACT_FX_USAGE", "USG_ACTIVE_RATE", "negative", 0.4, 3, "low", "Adjustment frictions can reduce discretionary usage"),
        ("LNK_0010", "EVT_0006", "usage", "impact_link", "P2P crossover milestone on payment normalization", "IMPACT_CROSSOVER_USAGE", "USG_P2P_COUNT", "positive", 1.1, 3, "medium", "Network effects after crossover point"),
        ("LNK_0011", "EVT_0007", "usage", "impact_link", "M-Pesa interoperability effect on transaction growth", "IMPACT_INTEROP_P2P", "USG_P2P_COUNT", "positive", 1.0, 4, "medium", "Interoperability reduces friction and expands reachable network"),
        ("LNK_0012", "EVT_0008", "usage", "impact_link", "EthioPay launch effect on formal rails usage", "IMPACT_ETHIOPAY_USAGE", "USG_P2P_VALUE", "positive", 0.8, 6, "medium", "Instant payment rails support higher digital value flows"),
        ("LNK_0013", "EVT_0009", "access", "impact_link", "NFIS II strategy effect on account ownership", "IMPACT_NFIS2_ACCESS", "ACC_OWNERSHIP", "positive", 1.2, 18, "medium", "National strategy expected to improve inclusion outcomes"),
        ("LNK_0014", "EVT_0009", "usage", "impact_link", "NFIS II strategy effect on usage outcomes", "IMPACT_NFIS2_USAGE", "USG_ACTIVE_RATE", "positive", 0.9, 18, "medium", "Policy coordination supports sustained usage"),
        ("LNK_0015", "EVT_0010", "usage", "impact_link", "Price increase effect on active digital users", "IMPACT_PRICE_ACTIVE", "USG_ACTIVE_RATE", "negative", 0.6, 2, "low", "Higher prices can suppress low-income usage intensity"),
    ]

    rows: list[dict[str, object]] = []
    for rid, parent_id, pillar, record_type, indicator, indicator_code, related_indicator, direction, magnitude, lag, confidence, evidence in links:
        rows.append(
            {
                "id": rid,
                "parent_id": parent_id,
                "record_type": record_type,
                "pillar": pillar,
                "category": "",
                "indicator": indicator,
                "indicator_code": indicator_code,
                "related_indicator": related_indicator,
                "value_numeric": pd.NA,
                "value_text": "",
                "unit": "percent",
                "observation_date": "",
                "event_date": "",
                "impact_direction": direction,
                "impact_magnitude": magnitude,
                "lag_months": lag,
                "source_name": "Task 1 modeled linkage",
                "source_url": "https://www.worldbank.org/en/publication/globalfindex",
                "source_type": "study",
                "confidence": confidence,
                "evidence_basis": evidence,
                "original_text": evidence,
                "collected_by": "Selam Analytics DS",
                "collection_date": "2026-07-21",
                "notes": "Added during Task 1 enrichment",
            }
        )

    return pd.DataFrame(rows)


def validate_schema(unified: pd.DataFrame, reference: pd.DataFrame) -> None:
    """Run lightweight schema and codebook checks."""
    missing = [col for col in REQUIRED_COLUMNS if col not in unified.columns]
    if missing:
        raise ValueError(f"Missing required unified columns: {missing}")

    if unified["id"].duplicated().any():
        dupes = unified.loc[unified["id"].duplicated(), "id"].tolist()
        raise ValueError(f"Duplicate record IDs found: {dupes[:5]}")

    if "field_name" not in reference.columns:
        raise ValueError("reference_codes.csv must include field_name column")


def export_processed(unified: pd.DataFrame) -> dict[str, Path]:
    """Export analysis-ready slices used in later tasks."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    enriched_path = PROCESSED_DIR / "ethiopia_fi_unified_data_enriched.csv"
    core_path = PROCESSED_DIR / "observations_events_targets.csv"
    impact_path = PROCESSED_DIR / "impact_links.csv"

    unified.to_csv(enriched_path, index=False)
    unified[unified["record_type"].isin(["observation", "event", "target"])].to_csv(core_path, index=False)
    unified[unified["record_type"] == "impact_link"].to_csv(impact_path, index=False)

    return {
        "enriched": enriched_path,
        "core": core_path,
        "impact": impact_path,
    }


def main() -> None:
    """Execute Task 1 pipeline and print status summary."""
    raw_unified, reference = load_inputs()
    normalized = normalize_unified(raw_unified)
    impact_links = build_impact_links()
    unified = pd.concat([normalized, impact_links], ignore_index=True)

    unified = unified.reindex(columns=REQUIRED_COLUMNS)
    validate_schema(unified, reference)
    outputs = export_processed(unified)

    print("Task 1 pipeline completed successfully.")
    print(f"Loaded unified raw records: {len(raw_unified)}")
    print(f"Loaded reference code rows: {len(reference)}")
    print(f"Output enriched records: {len(unified)}")
    print(f"Impact link records: {(unified['record_type'] == 'impact_link').sum()}")
    print(f"Wrote enriched dataset: {outputs['enriched']}")
    print(f"Wrote core dataset: {outputs['core']}")
    print(f"Wrote impact dataset: {outputs['impact']}")


if __name__ == "__main__":
    main()
