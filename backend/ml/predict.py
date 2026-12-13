
from pathlib import Path

import joblib

from backend.ml.preprocessing import prepare_text


BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "models" / "resume_job_matcher.joblib"


def predict_match(resume_text: str, job_description: str) -> dict:

    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run training first."
        )

    model = joblib.load(MODEL_PATH)

    combined_text = prepare_text(
        resume_text,
        job_description
    )

    prediction = int(model.predict([combined_text])[0])

    probabilities = model.predict_proba([combined_text])[0]

    class_index = list(model.classes_).index(1)

    confidence = float(probabilities[class_index])

    return {
        "prediction": prediction,
        "match_category": (
            "Good Match" if prediction == 1 else "Low Match"
        ),
        "confidence": round(confidence * 100, 2),
        "notice": (
            "Experimental ML classification based on a small "
            "demonstration dataset. Not a hiring recommendation."
        )
    }
