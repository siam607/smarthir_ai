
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
    "NumPy", "Scikit-learn", "SQLite", "n8n",
    "TCP/IP", "IPv4", "DNS", "DHCP", "VPN",
    "LAN", "WAN", "Linux", "Windows",
    "Wireshark", "Cisco", "Networking"
]


def extract_text_from_pdf(file_path: str) -> str:
    """Extract readable text from a PDF resume."""

    try:
        with pymupdf.open(file_path) as pdf_document:
            pages = [
                page.get_text("text")
                for page in pdf_document
                if page.get_text("text").strip()
            ]

        return "\n".join(pages).strip()

    except Exception as error:
        raise ValueError(
            f"Unable to extract text from PDF: {error}"
        )


def clean_lines(text: str) -> list:
    return [
        re.sub(r"\s+", " ", line).strip()
        for line in text.splitlines()
        if line.strip()
    ]


def extract_candidate_name(lines: list) -> str | None:
    excluded = {
        "resume", "curriculum vitae",
        "personal information", "personal details",
        "career objective", "professional summary",
        "education", "experience", "skills"
    }

    for line in lines[:12]:
        candidate = line.strip(" :-")

        if candidate.lower() in excluded:
            continue

        if re.search(r"@|\d", candidate):
            continue

        if re.match(
            r"^(linkedin|github|email|mobile|phone|contact)\s*:",
            candidate,
            re.IGNORECASE
        ):
            continue

        words = candidate.split()

        if 2 <= len(words) <= 5 and re.fullmatch(
            r"[A-Za-z][A-Za-z .'-]+",
            candidate
        ):
            return candidate.title()

    return None


def extract_email(text: str) -> str | None:
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group(0) if match else None


def extract_phone(text: str) -> str | None:
    matches = re.findall(
        r"(?<!\d)(?:\+?88[- ]?)?01[3-9](?:[- ]?\d){8}(?!\d)",
        text
    )

    if not matches:
        return None

    return re.sub(r"[\s-]", "", matches[0])


def extract_skills(text: str) -> list:
    found_skills = []

    for skill in SKILL_KEYWORDS:
        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_education(lines: list) -> list:
    """Extract education records and correctly identify passing years."""

    education = []

    degree_pattern = re.compile(
        r"\b(?:B\.?\s*S\.?\s*C\.?|M\.?\s*S\.?\s*C\.?|"
        r"Bachelor|Master|Diploma|Ph\.?D|Associate|SSC|HSC|"
        r"Secondary School Certificate|Higher Secondary Certificate)\b",
        re.IGNORECASE
    )

    institution_pattern = re.compile(
        r"University|College|Institute|School",
        re.IGNORECASE
    )

    result_pattern = re.compile(
        r"(?:CGPA|GPA|Grade)\s*:?\s*"
        r"([0-9.]+(?:\s*/\s*[0-9.]+)?)",
        re.IGNORECASE
    )

    degree_positions = [
        i for i, line in enumerate(lines)
        if degree_pattern.search(line)
    ]

    for position_index, degree_index in enumerate(degree_positions):

        next_degree_index = (
            degree_positions[position_index + 1]
            if position_index + 1 < len(degree_positions)
            else len(lines)
        )

        block_start = max(0, degree_index - 3)
        block_end = min(next_degree_index, degree_index + 6)

        block = lines[block_start:block_end]
        degree_line = lines[degree_index]

        institution = None
        result = None
        year = None

        for nearby in block:
            if institution_pattern.search(nearby):
                institution = nearby
                break

        for nearby in block:
            result_match = result_pattern.search(nearby)
            if result_match:
                result = result_match.group(1)
                break

        ongoing = bool(re.search(
            r"\b(?:running|ongoing|currently studying|present)\b",
            degree_line,
            re.IGNORECASE
        ))

        if not ongoing:
            for nearby in block:

                explicit_year = re.search(
                    r"Passing\s+Year\s*:?\s*((?:19|20)\d{2})",
                    nearby,
                    re.IGNORECASE
                )

                if explicit_year:
                    year = explicit_year.group(1)
                    break

                month_range = re.search(
                    r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
                    r"[a-z]*\s+(?:19|20)\d{2}\s*[-–]\s*"
                    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
                    r"[a-z]*\s+((?:19|20)\d{2})\b",
                    nearby,
                    re.IGNORECASE
                )

                if month_range:
                    year = month_range.group(1)
                    break

                date_range = re.search(
                    r"\b((?:19|20)\d{2})\s*[-–]\s*"
                    r"((?:19|20)\d{2})\b",
                    nearby
                )

                if date_range:
                    year = date_range.group(2)
                    break

                single_year = re.search(
                    r"\b((?:19|20)\d{2})\b",
                    nearby
                )

                if single_year:
                    year = single_year.group(1)

        education.append({
            "degree": degree_line,
            "institution": institution,
            "result": result,
            "passing_year": year
        })

    return education


def extract_experience(lines: list) -> list:
    """Extract work experience and exclude education records."""

    experience = []

    date_pattern = re.compile(
        r"\b(?:\d{1,2}\s+)?"
        r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
        r"[a-z]*\s+\d{4}\s*[-–]\s*"
        r"(?:(?:\d{1,2}\s+)?"
        r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
        r"[a-z]*\s+\d{4}|present|current)\b",
        re.IGNORECASE
    )

    education_context = re.compile(
        r"University|College|Institute|School|"
        r"B\.?S\.?C|Diploma|Bachelor|Master|"
        r"CGPA|GPA|Passing Year",
        re.IGNORECASE
    )

    section_headings = {
        "experience",
        "education",
        "skills",
        "skills summary",
        "projects",
        "certifications & training",
        "additional information"
    }

    date_positions = [
        i for i, line in enumerate(lines)
        if date_pattern.search(line)
    ]

    for date_index in date_positions:

        duration = lines[date_index]

        previous_lines = lines[
            max(0, date_index - 6):date_index
        ]

        previous_lines = [
            line for line in previous_lines
            if line.strip().lower().rstrip(":")
            not in section_headings
        ]

        if len(previous_lines) < 2:
            continue

        if any(
            education_context.search(line)
            for line in previous_lines
        ):
            continue

        onsite_index = next(
            (
                i for i, line in enumerate(previous_lines)
                if line.strip().lower() == "on-site"
            ),
            None
        )

        if onsite_index is not None:
            if onsite_index == 0:
                continue

            company = previous_lines[onsite_index - 1]

            designation = (
                previous_lines[onsite_index + 1]
                if onsite_index + 1 < len(previous_lines)
                else None
            )
        else:
            company = previous_lines[-2]
            designation = previous_lines[-1]

        if not company or not designation:
            continue

        experience.append({
            "company": company,
            "designation": designation,
            "duration": duration
        })

    return experience


def extract_resume_information(text: str) -> dict:
    """Extract structured information from resume."""

    lines = clean_lines(text)

    return {
        "candidate_name": extract_candidate_name(lines),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(lines),
        "experience": extract_experience(lines)
    }
