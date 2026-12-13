
import re


def clean_text(text: str) -> str:
    """Normalize resume or job description text."""

    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def prepare_text(resume_text: str, job_description: str) -> str:
    """Combine cleaned resume and job description."""

    resume = clean_text(resume_text)
    job = clean_text(job_description)

    return f"{resume} [SEP] {job}"
