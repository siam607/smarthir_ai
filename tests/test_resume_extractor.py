
from backend.services.resume_extractor import extract_resume_information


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
