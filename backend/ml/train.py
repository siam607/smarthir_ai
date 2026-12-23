
from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from backend.ml.preprocessing import prepare_text


BASE_DIR = Path(__file__).resolve().parents[2]

# Use the new 500-row dataset
DATASET_PATH = (
    BASE_DIR / "data" / "raw" / "resume_job_matches_500.csv"
)

MODEL_PATH = BASE_DIR / "models" / "resume_job_matcher.joblib"


def train_model():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = {
        "resume_text",
        "job_description",
        "label"
    }

    if not required_columns.issubset(df.columns):
        raise ValueError("Dataset columns are incomplete.")

    df = df.dropna(subset=list(required_columns)).copy()

    if df.empty:
        raise ValueError("Dataset is empty after removing missing values.")

    df["label"] = df["label"].astype(int)

    if set(df["label"].unique()) != {0, 1}:
        raise ValueError("Dataset must contain both label classes: 0 and 1.")

    df["text"] = df.apply(
        lambda row: prepare_text(
            row["resume_text"],
            row["job_description"]
        ),
        axis=1
    )

    X = df["text"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=5000,
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    ])

    model.fit(X_train, y_train)

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    print("\n========== MODEL TRAINING ==========")
    print("Model training completed successfully.")
    print(f"Dataset: {DATASET_PATH.name}")
    print(f"Total samples: {len(df)}")
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")

    print("\nLabel Distribution:")
    print(y.value_counts().sort_index())

    print(f"\nModel saved at: {MODEL_PATH}")

    return model, X_test, y_test


if __name__ == "__main__":
    train_model()
