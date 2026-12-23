"""Reusable preprocessing for the student outcome classification task."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "studentInfo.csv"

TARGET_COLUMN = "final_result"
IDENTIFIER_COLUMN = "id_student"

NUMERIC_FEATURES = ["num_of_prev_attempts", "studied_credits"]
CATEGORICAL_FEATURES = [
    "code_module",
    "code_presentation",
    "gender",
    "region",
    "highest_education",
    "imd_band",
    "age_band",
    "disability",
]


def standardize_imd_band(df):
    """Return a copy where the IMD label '10-20' is written as '10-20%'.

    This is a fixed spelling correction. It learns nothing from the data, so it
    is safe to apply before the train/test split.
    """
    df = df.copy()
    df["imd_band"] = df["imd_band"].replace({"10-20": "10-20%"})
    return df


def build_preprocessor() -> ColumnTransformer:
    """Build transformations that are fitted only when Pipeline.fit is called."""
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="Unknown")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, NUMERIC_FEATURES),
            ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def split_features_target_groups(df):
    """Return X, y, groups while keeping the identifier out of predictive features."""
    required = set(NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TARGET_COLUMN, IDENTIFIER_COLUMN])
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    df = standardize_imd_band(df)
    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES].copy()
    y = df[TARGET_COLUMN].copy()
    groups = df[IDENTIFIER_COLUMN].copy()
    return X, y, groups


def main() -> None:
    """Quick check that the preprocessing rules work."""
    df = pd.read_csv(DATA_PATH)
    X, y, groups = split_features_target_groups(df)

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_indices, test_indices = next(splitter.split(X, y, groups=groups))
    shared_students = set(groups.iloc[train_indices]) & set(groups.iloc[test_indices])

    # Learn the rules from training data only, then apply them to test data.
    preprocessor = build_preprocessor()
    train_ready = preprocessor.fit_transform(X.iloc[train_indices])
    test_ready = preprocessor.transform(X.iloc[test_indices])
    names = preprocessor.get_feature_names_out()
    missing_after = np.isnan(train_ready).sum() + np.isnan(test_ready).sum()

    print("Rows kept:", len(X))
    print("id_student in X:", IDENTIFIER_COLUMN in X.columns)
    print("Students in both train and test:", len(shared_students))
    print("IMD columns:", [name for name in names if name.startswith("imd_band")])
    print("Missing after preprocessing:", missing_after)
    print("Train shape:", train_ready.shape)
    print("Test shape:", test_ready.shape)


if __name__ == "__main__":
    main()
