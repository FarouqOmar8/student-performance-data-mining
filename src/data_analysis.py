"""Data audit and exploratory analysis for studentInfo.csv."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from src.preprocessing import standardize_imd_band

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"
REPORTS_DIR = ROOT / "reports"

EXPECTED_COLUMNS = [
    "code_module", "code_presentation", "id_student", "gender", "region",
    "highest_education", "imd_band", "age_band", "num_of_prev_attempts",
    "studied_credits", "disability", "final_result",
]

RESULT_ORDER = ["Pass", "Distinction", "Fail", "Withdrawn"]
RESULT_COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600"]

CATEGORICAL_COLUMNS = [
    "gender", "region", "highest_education", "age_band",
    "disability", "imd_band", "code_module", "code_presentation",
]
NUMERIC_COLUMNS = ["num_of_prev_attempts", "studied_credits"]


def audit_details(df):
    """Check repeated students, IMD labels, hidden missing values and high values."""
    records_per_student = df["id_student"].value_counts()
    print("\n--- REPEATED STUDENTS ---")
    print("Students with more than one record:", (records_per_student > 1).sum())
    print("Extra records after the first:", len(df) - len(records_per_student))
    print("Most records for one student:", records_per_student.max())

    key = ["id_student", "code_module", "code_presentation"]
    print("Repeated student + course + presentation:", df.duplicated(subset=key).sum())

    print("\n--- IMD LABELS (before cleaning) ---")
    print(df["imd_band"].value_counts(dropna=False))

    print("\n--- HIDDEN MISSING VALUES ---")
    for column in CATEGORICAL_COLUMNS:
        hidden = df[column].isin(["?", "Unknown", "NA", ""]).sum()
        print(f"{column}: {hidden}")

    print("\n--- NUMERIC COLUMNS ---")
    print(df[NUMERIC_COLUMNS].describe())
    print("studied_credits above 300:", (df["studied_credits"] > 300).sum())
    print("num_of_prev_attempts above 3:", (df["num_of_prev_attempts"] > 3).sum())
    df[NUMERIC_COLUMNS].describe().to_csv(REPORTS_DIR / "numeric_summary.csv")


def compare_with_result(df, column):
    """Save a table and chart comparing one column with final_result."""
    counts = pd.crosstab(df[column], df["final_result"])[RESULT_ORDER]
    percent = counts.div(counts.sum(axis=1), axis=0) * 100

    table = percent.round(1)
    table["records"] = counts.sum(axis=1)
    table.to_csv(REPORTS_DIR / f"{column}_by_result.csv")

    percent.index = [f"{name} (n={counts.loc[name].sum():,})" for name in percent.index]
    ax = percent.plot(
        kind="barh", stacked=True, color=RESULT_COLORS,
        edgecolor="white", width=0.75, figsize=(10, 2 + 0.45 * len(percent)),
    )
    for bars in ax.containers:
        ax.bar_label(bars, fmt="%.0f%%", label_type="center", fontsize=8)
    ax.invert_yaxis()
    ax.set_title(f"Final result by {column}")
    ax.set_xlabel("Percentage of records")
    ax.set_ylabel("")
    ax.set_xlim(0, 100)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(title="Final result", bbox_to_anchor=(1.01, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / f"{column}_by_result.png", dpi=150)
    plt.close()


def analyze_numeric(df):
    """Save a histogram and box plot for each numeric column."""
    for column in NUMERIC_COLUMNS:
        print(f"\n{column} by final_result:")
        print(df.groupby("final_result")[column].describe().round(2))

        fig, (left, right) = plt.subplots(1, 2, figsize=(12, 5))

        bins = range(0, 8) if column == "num_of_prev_attempts" else 30
        left.hist(df[column], bins=bins, color="#257de0", edgecolor="white")
        left.set_title(f"Distribution of {column}")
        left.set_xlabel(column)
        left.set_ylabel("Number of records")

        groups = [df.loc[df["final_result"] == result, column] for result in RESULT_ORDER]
        right.boxplot(groups)
        right.set_xticks(range(1, len(RESULT_ORDER) + 1), RESULT_ORDER)
        right.set_title(f"{column} by final result")
        right.set_ylabel(column)

        plt.tight_layout()
        plt.savefig(REPORTS_DIR / f"{column}_distribution.png", dpi=150)
        plt.close()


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

    audit_details(df)

    # Used for charts only. The model handles missing values inside the Pipeline.
    eda = standardize_imd_band(df)
    eda["imd_band"] = eda["imd_band"].fillna("Unknown")
    for column in CATEGORICAL_COLUMNS:
        compare_with_result(eda, column)

    # Few records have 3 or more previous attempts, so they are grouped.
    eda["prev_attempts_group"] = eda["num_of_prev_attempts"].astype(str).replace(
        {"3": "3+", "4": "3+", "5": "3+", "6": "3+"}
    )
    compare_with_result(eda, "prev_attempts_group")
    analyze_numeric(eda)

    print(f"\nAnalysis outputs saved in: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
