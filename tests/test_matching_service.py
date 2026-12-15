
import pytest

from backend.services.matching_service import (
    match_resume_with_job,
    calculate_match_score,
    extract_job_skills
)


def test_matching_score():
    result = match_resume_with_job(
        ["Python", "SQL", "FastAPI"],
        "We need Python, FastAPI, Docker and AWS."
    )

    assert result["match_score"] == 50.0
    assert result["matched_skills_count"] == 2
    assert result["missing_skills_count"] == 2


def test_matching_skills():
    result = match_resume_with_job(
        ["Python", "FastAPI"],
        "Looking for Python, FastAPI and Docker."
    )

    assert "Python" in result["matching_skills"]
    assert "FastAPI" in result["matching_skills"]
    assert "Docker" in result["missing_skills"]


def test_empty_job_description():
    with pytest.raises(ValueError):
        match_resume_with_job(["Python"], "")


def test_no_recognized_skills():
    with pytest.raises(ValueError):
        match_resume_with_job(
            ["Python"],
            "We need a hardworking candidate."
        )


def test_calculate_match_score():
    score = calculate_match_score(
        ["Python", "SQL"],
        ["Python", "SQL", "Docker", "AWS"]
    )

    assert score == 50.0


def test_extract_job_skills():
    skills = extract_job_skills(
        "We need Python, Django and Machine Learning."
    )

    assert "Python" in skills
    assert "Django" in skills
    assert "Machine Learning" in skills
