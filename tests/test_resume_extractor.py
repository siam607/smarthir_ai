
from backend.services.resume_extractor import (
    extract_resume_information,
    extract_education,
    extract_experience,
    extract_skills
)


def test_resume_information_extraction():

    sample_resume = """
    Md. Sabbir Ahmed Siam
    Email: eng.sabbirahmedsiam@gmail.com
    Mobile: +8801795-371990

    SKILLS
    Python, SQL, JavaScript, Machine Learning,
    Deep Learning, FastAPI, Django, PostgreSQL,
    PyTorch, TensorFlow, LangChain, CrewAI
    """

    result = extract_resume_information(sample_resume)

    assert result["candidate_name"] == "Md. Sabbir Ahmed Siam"
    assert result["email"] == "eng.sabbirahmedsiam@gmail.com"
    assert result["phone"] is not None

    assert "Python" in result["skills"]
    assert "SQL" in result["skills"]
    assert "Machine Learning" in result["skills"]
    assert "FastAPI" in result["skills"]
    assert "Django" in result["skills"]


def test_empty_resume():

    result = extract_resume_information("")

    assert result["candidate_name"] is None
    assert result["email"] is None
    assert result["phone"] is None
    assert result["skills"] == []
    assert result["education"] == []
    assert result["experience"] == []


def test_skill_extraction():

    sample_text = """
    Python, Machine Learning, FastAPI,
    Django, PostgreSQL, Docker
    """

    skills = extract_skills(sample_text)

    assert "Python" in skills
    assert "Machine Learning" in skills
    assert "FastAPI" in skills
    assert "Django" in skills
    assert "Docker" in skills


def test_education_extraction():

    sample_lines = [
        "Education",
        "Bachelor of Science in Computer Science",
        "Northern University Bangladesh",
        "CGPA: 3.75",
        "Passing Year: 2025",
        "Experience"
    ]

    result = extract_education(sample_lines)

    assert len(result) == 1
    assert "Bachelor" in result[0]["degree"]
    assert result[0]["institution"] == "Northern University Bangladesh"
    assert result[0]["result"] == "3.75"
    assert result[0]["passing_year"] == "2025"


def test_experience_extraction():

    sample_lines = [
        "Experience",
        "ABC Technologies",
        "Software Engineer",
        "Jan 2024 - Dec 2024",
        "Education"
    ]

    result = extract_experience(sample_lines)

    assert len(result) == 1
    assert result[0]["company"] == "ABC Technologies"
    assert result[0]["designation"] == "Software Engineer"
    assert "2024" in result[0]["duration"]
