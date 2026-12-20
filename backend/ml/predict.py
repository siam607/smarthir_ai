
from pathlib import Path
import joblib

from backend.ml.preprocessing import prepare_text


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "resume_job_matcher.joblib"

_model = None


def load_model():
    global _model

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. Run training first."
            )

        _model = joblib.load(MODEL_PATH)

    return _model


def predict_match(resume_text: str, job_description: str) -> dict:

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    model = load_model()

    combined_text = prepare_text(
        resume_text,
        job_description
    )

    prediction = int(model.predict([combined_text])[0])

    probabilities = model.predict_proba([combined_text])[0]
    class_index = list(model.classes_).index(1)

    probability = float(probabilities[class_index])

    return {
        "prediction": prediction,
        "match_category": (
            "Good Match" if prediction == 1 else "Low Match"
        ),
        "confidence": round(probability * 100, 2),
        "notice": (
            "Experimental ML classification based on a small "
            "demonstration dataset. Probability is not verified "
            "accuracy or a hiring recommendation."
        )
    }
