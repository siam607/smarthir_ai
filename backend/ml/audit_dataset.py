
import re
import pandas as pd

from backend.ml.generate_dataset import JOB_PROFILES


DATASET_PATH = "data/raw/resume_job_matches_500.csv"


def contains_skill(text, skill):
    pattern = (
        r"(?<![A-Za-z0-9])"
        + re.escape(skill)
        + r"(?![A-Za-z0-9])"
    )
    return bool(re.search(pattern, text, re.IGNORECASE))


def audit_dataset():
    try:
        df = pd.read_csv(DATASET_PATH)
    except FileNotFoundError:
        print(f"ERROR: Dataset not found: {DATASET_PATH}")
        return

    required_columns = {"resume_text", "job_description", "label"}

    if not required_columns.issubset(df.columns):
        print("ERROR: Dataset is missing required columns.")
        print("Available columns:", list(df.columns))
        return

    if not isinstance(JOB_PROFILES, dict):
        print("ERROR: JOB_PROFILES is not a dictionary.")
        return

    results = []

    for _, row in df.iterrows():
        resume = str(row["resume_text"])
        job_description = str(row["job_description"])
        label = int(row["label"])

        matched_profile = None

        # JOB_PROFILES is a dictionary
        for profile in JOB_PROFILES.values():
            if profile["title"] in job_description:
                matched_profile = profile
                break

        if matched_profile is None:
            continue

        required_skills = matched_profile["required"]

        matched_required = [
            skill for skill in required_skills
            if contains_skill(resume, skill)
        ]

        coverage = len(matched_required)

        results.append({
            "label": label,
            "coverage": coverage,
            "matched_skills": ", ".join(matched_required),
            "required_count": len(required_skills)
        })

    audit = pd.DataFrame(results)

    if audit.empty:
        print("ERROR: No records could be audited.")
        return

    print("\n========== DATASET AUDIT ==========")
    print("Total records:", len(df))
    print("Audited records:", len(audit))
    print("Skipped records:", len(df) - len(audit))

    print("\nLabel Distribution:")
    print(df["label"].value_counts().sort_index())

    print("\nRequired Skill Coverage:")
    print(audit.groupby("label")["coverage"].describe())

    positive_correct = len(
        audit[
            (audit["label"] == 1) &
            (audit["coverage"] >= 3)
        ]
    )

    negative_correct = len(
        audit[
            (audit["label"] == 0) &
            (audit["coverage"] <= 1)
        ]
    )

    positive_total = len(audit[audit["label"] == 1])
    negative_total = len(audit[audit["label"] == 0])

    print("\n========== LABEL QUALITY ==========")

    if positive_total:
        print(
            f"Good Match: {positive_correct}/{positive_total} "
            "have at least 3 required skills."
        )

    if negative_total:
        print(
            f"Low Match: {negative_correct}/{negative_total} "
            "have at most 1 required skill."
        )

    print("\nUnexpected Good Match records:")
    print(
        audit[
            (audit["label"] == 1) &
            (audit["coverage"] < 3)
        ].head(10).to_string(index=False)
    )

    print("\nUnexpected Low Match records:")
    print(
        audit[
            (audit["label"] == 0) &
            (audit["coverage"] > 1)
        ].head(10).to_string(index=False)
    )

    print("\n========== AUDIT COMPLETED ==========")


if __name__ == "__main__":
    audit_dataset()
