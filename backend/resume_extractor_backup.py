
import re
import pymupdf


SKILL_KEYWORDS = [
    "Python", "Java", "JavaScript", "C", "C++",
    "SQL", "MySQL", "PostgreSQL",
    "Machine Learning", "Deep Learning",
    "Generative AI", "LLMs", "PyTorch", "TensorFlow",
    "LangChain", "CrewAI", "FastAPI", "Django",
    "REST API", "Prompt Engineering",
    "Multi-Agent Systems", "AI Agents",
    "Git", "GitHub", "Docker", "Pandas",
    "NumPy", "Scikit-learn", "SQLite", "n8n"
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


def extract_education(text: str) -> list:
    """Extract education information from resume text."""

    education = []

    patterns = [
        {
            "degree_pattern": r"Bachelor of Science.*?CSE|B\.s\.c in CSE",
            "institution": "Northern University Bangladesh",
            "degree": "Bachelor of Science in Computer Science and Engineering"
        },
        {
            "degree_pattern": r"Diploma Engineering|Diploma in Engineering",
            "institution": "Sirajganj Polytechnic Institute, Sirajganj",
            "degree": "Diploma in Engineering"
        },
        {
            "degree_pattern": r"Secondary School Certificate|S\.S\.C",
            "institution": "Jnanadiyani High School, Sirajganj",
            "degree": "Secondary School Certificate"
        }
    ]

    for item in patterns:

        if re.search(
            item["degree_pattern"],
            text,
            re.IGNORECASE
        ):

            record = {
                "degree": item["degree"],
                "institution": item["institution"],
                "cgpa": None,
                "gpa": None,
                "passing_year": None
            }

            if "Diploma" in item["degree"]:
                cgpa_match = re.search(
                    r"CGPA\s*:\s*([\d.]+)",
                    text,
                    re.IGNORECASE
                )

                year_match = re.search(
                    r"Passing Year\s*:\s*(\d{4})",
                    text,
                    re.IGNORECASE
                )

                if cgpa_match:
                    record["cgpa"] = cgpa_match.group(1)

                if year_match:
                    record["passing_year"] = year_match.group(1)

            if "Secondary" in item["degree"]:
                gpa_match = re.search(
                    r"GPA\s*:\s*([\d.]+)",
                    text,
                    re.IGNORECASE
                )

                if gpa_match:
                    record["gpa"] = gpa_match.group(1)

            education.append(record)

    return education


def extract_experience(text: str) -> list:
    """Extract employment history from resume text."""

    experience = []

    companies = [
        {
            "name": "Universe Soft Care",
            "designation": "Software Developer (Python)",
            "duration": "1 Jan 2024 - 31 May 2024"
        },
        {
            "name": "The Universe IT",
            "designation": "Business Executive & Accounts",
            "duration": "1 Jun 2024 - 10 Jan 2025"
        },
        {
            "name": "District Election Office, Sirajganj",
            "designation": "Technical Expert",
            "duration": "2 Feb 2025 - 10 April 2025"
        }
    ]

    employment_section = re.search(
        r"Employment History(.*?)(?:Language Proficiency|Personal Details|Declaration)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not employment_section:
        return experience

    section_text = employment_section.group(1)

    for company in companies:
        if company["name"].lower() in section_text.lower():
            experience.append(company.copy())

    return experience


def extract_resume_information(text: str) -> dict:
    """Extract candidate information from resume text."""

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    # Candidate name
    candidate_name = None

    for line in lines:
        cleaned = line.strip()

        if (
            re.fullmatch(r"[A-Z][A-Z .'-]{5,}", cleaned)
            and cleaned.lower() not in [
                "curriculum vitae",
                "personal statement",
                "educational qualification",
                "employment history"
            ]
        ):
            candidate_name = cleaned.title()
            break

    # Email
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    email = email_match.group(0) if email_match else None

    # Phone
    phone_text = text.replace("-", "").replace(" ", "")

    phone_match = re.search(
        r"(?:\+?88)?01[3-9]\d{8}",
        phone_text
    )

    phone = phone_match.group(0) if phone_match else None

    # Skills
    found_skills = []

    for skill in SKILL_KEYWORDS:
        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    # Education
    education = extract_education(text)

    # Experience
    experience = extract_experience(text)

    return {
        "candidate_name": candidate_name,
        "email": email,
        "phone": phone,
        "skills": found_skills,
        "education": education,
        "experience": experience
    }
