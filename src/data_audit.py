"""Basic data-quality audit for the OULAD studentInfo.csv file."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"
REPORT_DIR = ROOT / "reports" / "eda"

EXPECTED_COLUMNS = [
    "code_module", "code_presentation", "id_student", "gender", "region",
    "highest_education", "imd_band", "age_band", "num_of_prev_attempts",
    "studied_credits", "disability", "final_result",
]


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Place studentInfo.csv in data/raw/ (see data/raw/README.md)."
        )

    df = pd.read_csv(DATA_PATH)
    missing_columns = sorted(set(EXPECTED_COLUMNS) - set(df.columns))
    if missing_columns:
        raise ValueError(f"Dataset is missing expected columns: {missing_columns}")

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    missing = df.isna().sum().rename("missing_count").to_frame()
    missing["missing_percent"] = (missing["missing_count"] / len(df) * 100).round(2)
    missing.to_csv(REPORT_DIR / "missing_values.csv")

    target_counts = (
        df["final_result"]
        .value_counts(dropna=False)
        .rename_axis("final_result")
        .reset_index(name="count")
    )
    target_counts.to_csv(REPORT_DIR / "target_distribution.csv", index=False)

    print(f"Shape: {df.shape}")
    print(f"Exact duplicate rows: {df.duplicated().sum()}")
    print(f"Unique students: {df['id_student'].nunique()}")
    print("\nMissing values:")
    print(missing.sort_values("missing_count", ascending=False))
    print("\nTarget distribution:")
    print(target_counts)
    print(f"\nAudit reports saved to: {REPORT_DIR}")


if __name__ == "__main__":
    main()
