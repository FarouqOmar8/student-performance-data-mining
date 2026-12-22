"""Data audit and basic exploratory analysis for studentInfo.csv."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"
REPORTS_DIR = ROOT / "reports"

EXPECTED_COLUMNS = [
    "code_module", "code_presentation", "id_student", "gender", "region",
    "highest_education", "imd_band", "age_band", "num_of_prev_attempts",
    "studied_credits", "disability", "final_result",
]


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Place studentInfo.csv inside data/raw/ before running this script."
        )

    df = pd.read_csv(DATA_PATH)
    missing_columns = sorted(set(EXPECTED_COLUMNS) - set(df.columns))
    if missing_columns:
        raise ValueError(f"Missing expected columns: {missing_columns}")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    print("\n--- DATA OVERVIEW ---")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Exact duplicate rows: {df.duplicated().sum():,}")
    print(f"Unique students: {df['id_student'].nunique():,}")
    print("\nColumn types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isna().sum().sort_values(ascending=False))

    missing = df.isna().sum().rename("missing_count").to_frame()
    missing["missing_percent"] = (missing["missing_count"] / len(df) * 100).round(2)
    missing.to_csv(REPORTS_DIR / "missing_values.csv")

    target_counts = df["final_result"].value_counts(dropna=False)
    target_counts.rename_axis("final_result").reset_index(name="count").to_csv(
        REPORTS_DIR / "target_distribution.csv", index=False
    )

    ax = target_counts.plot(kind="bar", rot=0, figsize=(8, 5))
    ax.set_title("Distribution of Final Results")
    ax.set_xlabel("Final result")
    ax.set_ylabel("Number of records")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "final_result_distribution.png", dpi=150)
    plt.close()

    print(f"\nAnalysis outputs saved in: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
