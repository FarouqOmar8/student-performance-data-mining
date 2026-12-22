"""Train and compare the required baseline classifiers."""
from pathlib import Path

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import GroupShuffleSplit
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from src.preprocessing import build_preprocessor, split_features_target_groups

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"
OUTPUT_DIR = ROOT / "reports" / "model_evaluation"
RANDOM_STATE = 42


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Place studentInfo.csv in data/raw/ (see data/raw/README.md)."
        )

    df = pd.read_csv(DATA_PATH).dropna(subset=["final_result"])
    X, y, groups = split_features_target_groups(df)

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RANDOM_STATE)
    train_idx, test_idx = next(splitter.split(X, y, groups=groups))

    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
    train_groups = set(groups.iloc[train_idx])
    test_groups = set(groups.iloc[test_idx])
    if train_groups.intersection(test_groups):
        raise RuntimeError("Group leakage detected: a student appears in both data splits.")

    classifiers = {
        "Decision Tree": DecisionTreeClassifier(
            random_state=RANDOM_STATE, class_weight="balanced"
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            random_state=RANDOM_STATE,
            class_weight="balanced_subsample",
            n_jobs=-1,
        ),
        "Gaussian Naive Bayes": GaussianNB(),
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    labels = sorted(y.unique())
    rows = []

    for model_name, classifier in classifiers.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", build_preprocessor()),
                ("classifier", classifier),
            ]
        )
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)

        p_macro, r_macro, f_macro, _ = precision_recall_fscore_support(
            y_test, predictions, average="macro", zero_division=0
        )
        p_weighted, r_weighted, f_weighted, _ = precision_recall_fscore_support(
            y_test, predictions, average="weighted", zero_division=0
        )
        rows.append(
            {
                "model": model_name,
                "accuracy": accuracy_score(y_test, predictions),
                "precision_macro": p_macro,
                "recall_macro": r_macro,
                "f1_macro": f_macro,
                "precision_weighted": p_weighted,
                "recall_weighted": r_weighted,
                "f1_weighted": f_weighted,
            }
        )

        matrix = confusion_matrix(y_test, predictions, labels=labels)
        pd.DataFrame(matrix, index=labels, columns=labels).to_csv(
            OUTPUT_DIR / f"{model_name.lower().replace(' ', '_')}_confusion_matrix.csv"
        )
        print(f"Finished: {model_name}")

    comparison = pd.DataFrame(rows).sort_values("f1_macro", ascending=False)
    comparison.to_csv(OUTPUT_DIR / "model_comparison.csv", index=False)
    print("\nModel comparison:")
    print(comparison.to_string(index=False))
    print(f"\nEvaluation files saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
