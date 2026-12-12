
import re
import pymupdf


# Skills supported by the initial rule-based extractor
SKILL_KEYWORDS = [
    "Python",
    "Java",
    "JavaScript",
    "C",
    "C++",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "Machine Learning",
    "Deep Learning",
    "Generative AI",
    "LLMs",
    "PyTorch",
    "TensorFlow",
    "LangChain",
    "CrewAI",
    "FastAPI",
    "Django",
    "REST API",
    "Prompt Engineering",
    "Multi-Agent Systems",
    "AI Agents",
    "Git",
    "GitHub",
    "Docker",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "SQLite",
    "n8n"
]


def extract_text_from_pdf(file_path: str) -> str:
    """Extract readable text from a PDF resume."""

    extracted_text = []

    try:
        with pymupdf.open(file_path) as pdf_document:
            for page in pdf_document:
                page_text = page.get_text("text")

                if page_text.strip():
                    extracted_text.append(page_text)

        return "\n".join(extracted_text).strip()

    except Exception as error:
        raise ValueError(
            f"Unable to extract text from PDF: {error}"
        )


def extract_resume_information(text: str) -> dict:
    """Extract basic candidate information and skills."""

    # Email extraction
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    email = email_match.group(0) if email_match else None

    # Phone extraction
    phone_text = text.replace("-", "").replace(" ", "")

    phone_match = re.search(
        r"(?:\+?88)?01[3-9]\d{8}",
        phone_text
    )

    phone = phone_match.group(0) if phone_match else None

    # Candidate name extraction
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    candidate_name = lines[0] if lines else None

    # Skills extraction
    found_skills = []

    for skill in SKILL_KEYWORDS:
        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return {
        "candidate_name": candidate_name,
        "email": email,
        "phone": phone,
        "skills": found_skills
    }
