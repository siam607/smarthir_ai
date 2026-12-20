
from pathlib import Path

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold, cross_validate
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
DATASET_PATH = BASE_DIR / "data" / "raw" / "resume_job_matches.csv"


def evaluate_model():

    df = pd.read_csv(DATASET_PATH)

    df = df.dropna(
        subset=["resume_text", "job_description", "label"]
    )

    X = df.apply(
        lambda row: prepare_text(
            row["resume_text"],
            row["job_description"]
        ),
        axis=1
    )

    y = df["label"].astype(int)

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
    print(f"Total samples: {len(df)}")
    print(f"Number of folds: 5")

    for metric in scoring:
        scores = results[f"test_{metric}"]

        print(
            f"{metric.capitalize()}: "
            f"{scores.mean():.4f} "
            f"(+/- {scores.std():.4f})"
        )

    # Final model training using all available data
    model.fit(X, y)

    predictions = model.predict(X)

    print("\n========== TRAINING DATA DIAGNOSTICS ==========")
    print(
        "Confusion Matrix:\n",
        confusion_matrix(y, predictions, labels=[0, 1])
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

    print(
        "\nNote: Training-data scores are not independent test results."
    )
    print(
        "Dataset contains only 24 samples. "
        "Cross-validation results are preliminary."
    )


if __name__ == "__main__":
    evaluate_model()
