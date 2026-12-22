"""Train and evaluate the required student-outcome classifiers."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    ConfusionMatrixDisplay,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import GroupShuffleSplit
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.preprocessing import build_preprocessor, split_features_target_groups

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"
REPORTS_DIR = ROOT / "reports"
RANDOM_STATE = 42


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Place studentInfo.csv inside data/raw/ before running this script."
        )

    df = pd.read_csv(DATA_PATH).dropna(subset=["final_result"])
    X, y, groups = split_features_target_groups(df)

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RANDOM_STATE)
    train_indices, test_indices = next(splitter.split(X, y, groups=groups))

    X_train, X_test = X.iloc[train_indices], X.iloc[test_indices]
    y_train, y_test = y.iloc[train_indices], y.iloc[test_indices]

    train_students = set(groups.iloc[train_indices])
    test_students = set(groups.iloc[test_indices])
    if train_students.intersection(test_students):
        raise RuntimeError("Data leakage: a student appears in both train and test sets.")

    models = {
        "Decision Tree": DecisionTreeClassifier(
            random_state=RANDOM_STATE, class_weight="balanced"
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            random_state=RANDOM_STATE,
            class_weight="balanced_subsample",
            n_jobs=-1,
        ),
        "Gaussian Naive Bayes": GaussianNB(),
    }

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    labels = sorted(y.unique())
    results = []

    for model_name, classifier in models.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessing", build_preprocessor()),
                ("classifier", classifier),
            ]
        )
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)

        precision_macro, recall_macro, f1_macro, _ = precision_recall_fscore_support(
            y_test, predictions, average="macro", zero_division=0
        )
        precision_weighted, recall_weighted, f1_weighted, _ = (
            precision_recall_fscore_support(
                y_test, predictions, average="weighted", zero_division=0
            )
        )

        results.append(
            {
                "model": model_name,
                "accuracy": accuracy_score(y_test, predictions),
                "precision_macro": precision_macro,
                "recall_macro": recall_macro,
                "f1_macro": f1_macro,
                "precision_weighted": precision_weighted,
                "recall_weighted": recall_weighted,
                "f1_weighted": f1_weighted,
            }
        )

        matrix = confusion_matrix(y_test, predictions, labels=labels)
        safe_name = model_name.lower().replace(" ", "_")
        pd.DataFrame(matrix, index=labels, columns=labels).to_csv(
            REPORTS_DIR / f"{safe_name}_confusion_matrix.csv"
        )

        display = ConfusionMatrixDisplay(confusion_matrix=matrix, display_labels=labels)
        display.plot(xticks_rotation=30, values_format="d")
        plt.title(f"{model_name} — Confusion Matrix")
        plt.tight_layout()
        plt.savefig(REPORTS_DIR / f"{safe_name}_confusion_matrix.png", dpi=150)
        plt.close()

        print(f"Finished: {model_name}")

    comparison = pd.DataFrame(results).sort_values("f1_macro", ascending=False)
    comparison.to_csv(REPORTS_DIR / "model_comparison.csv", index=False)

    print("\n--- MODEL COMPARISON ---")
    print(comparison.to_string(index=False))
    print(f"\nResults saved in: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
