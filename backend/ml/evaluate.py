
from pathlib import Path

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold, cross_validate, cross_val_predict
from sklearn.metrics import (
    make_scorer,
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
    confusion_matrix,
    classification_report
)

from backend.ml.preprocessing import prepare_text


BASE_DIR = Path(__file__).resolve().parents[2]

# Use the new 500-row dataset
DATASET_PATH = (
    BASE_DIR / "data" / "raw" / "resume_job_matches_500.csv"
)


def evaluate_model():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = [
        "resume_text",
        "job_description",
        "label"
    ]

    if not set(required_columns).issubset(df.columns):
        raise ValueError("Dataset columns are incomplete.")

    df = df.dropna(subset=required_columns).copy()

    if len(df) < 5:
        raise ValueError("At least 5 samples are required.")

    df["label"] = df["label"].astype(int)

    if set(df["label"].unique()) != {0, 1}:
        raise ValueError("Dataset must contain both label classes.")

    if df["label"].value_counts().min() < 5:
        raise ValueError(
            "Each class must contain at least 5 samples for 5-fold CV."
        )

    X = df.apply(
        lambda row: prepare_text(
            row["resume_text"],
            row["job_description"]
        ),
        axis=1
    )

    y = df["label"]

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

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    scoring = {
        "accuracy": "accuracy",
        "precision": make_scorer(
            precision_score,
            zero_division=0
        ),
        "recall": make_scorer(
            recall_score,
            zero_division=0
        ),
        "f1": make_scorer(
            f1_score,
            zero_division=0
        )
    }

    results = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=scoring
    )

    print("\n========== 5-FOLD CROSS VALIDATION ==========")
    print(f"Dataset: {DATASET_PATH.name}")
    print(f"Total samples: {len(df)}")
    print("Number of folds: 5")

    print("\nLabel Distribution:")
    print(y.value_counts().sort_index())

    for metric in scoring:
        scores = results[f"test_{metric}"]

        print(
            f"{metric.capitalize()}: "
            f"{scores.mean():.4f} (+/- {scores.std():.4f})"
        )

    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=cv
    )

    print("\n========== OUT-OF-FOLD EVALUATION ==========")

    print("\nConfusion Matrix:")
    print(
        confusion_matrix(
            y,
            predictions,
            labels=[0, 1]
        )
    )

    print("\nClassification Report:")
    print(
        classification_report(
            y,
            predictions,
            labels=[0, 1],
            target_names=["Low Match", "Good Match"],
            zero_division=0
        )
    )

    print("\n========== EVALUATION SUMMARY ==========")

    print(
        f"Accuracy:  "
        f"{accuracy_score(y, predictions):.4f}"
    )

    print(
        f"Precision: "
        f"{precision_score(y, predictions, zero_division=0):.4f}"
    )

    print(
        f"Recall:    "
        f"{recall_score(y, predictions, zero_division=0):.4f}"
    )

    print(
        f"F1-score:  "
        f"{f1_score(y, predictions, zero_division=0):.4f}"
    )

    print("\nIMPORTANT:")
    print("This is a synthetic demonstration dataset.")
    print("Results do not establish real-world hiring performance.")
    print("Further evaluation on diverse, independently labeled resumes is needed.")

    print("\n========== EVALUATION COMPLETED ==========")


if __name__ == "__main__":
    evaluate_model()
