
import re


SKILL_KEYWORDS = [
    "Python", "Java", "JavaScript", "C", "C++",
    "SQL", "MySQL", "PostgreSQL", "SQLite",
    "Machine Learning", "Deep Learning",
    "Generative AI", "LLMs", "PyTorch", "TensorFlow",
    "LangChain", "CrewAI", "FastAPI", "Django",
    "REST API", "Prompt Engineering",
    "Multi-Agent Systems", "AI Agents",
    "Git", "GitHub", "Docker", "Pandas",
    "NumPy", "Scikit-learn", "n8n",
    "TCP/IP", "IPv4", "DNS", "DHCP", "VPN",
    "LAN", "WAN", "Linux", "Windows",
    "Wireshark", "Cisco", "Networking",
    "AWS", "Azure", "GCP"
]


def normalize_skill(skill: str) -> str:
    """Normalize a skill name for comparison."""

    return re.sub(
        r"\s+",
        " ",
        skill.strip().lower()
    )


def extract_job_skills(job_description: str) -> list:
    """Extract known technical skills from job description."""

    if not job_description or not job_description.strip():
        return []

    found_skills = []

    for skill in SKILL_KEYWORDS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(
            pattern,
            job_description,
            re.IGNORECASE
        ):
            found_skills.append(skill)

    return found_skills


def calculate_match_score(
    resume_skills: list,
    job_skills: list
) -> float:
    """Calculate skill overlap percentage."""

    if not job_skills:
        return 0.0

    resume_normalized = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    job_normalized = {
        normalize_skill(skill)
        for skill in job_skills
    }

    matched = resume_normalized.intersection(
        job_normalized
    )

    score = (
        len(matched) / len(job_normalized)
    ) * 100

    return round(score, 2)


def match_resume_with_job(
    resume_skills: list,
    job_description: str
) -> dict:
    """Compare resume skills with job requirements."""

    if not isinstance(resume_skills, list):
        raise ValueError(
            "Resume skills must be provided as a list."
        )

    if not isinstance(job_description, str):
        raise ValueError(
            "Job description must be a string."
        )

    if not job_description.strip():
        raise ValueError(
            "Job description cannot be empty."
        )

    cleaned_resume_skills = [
        skill.strip()
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    ]

    job_skills = extract_job_skills(
        job_description
    )

    if not job_skills:
        raise ValueError(
            "No recognized technical skills found "
            "in the job description."
        )

    resume_skill_map = {
        normalize_skill(skill): skill
        for skill in cleaned_resume_skills
    }

    job_skill_map = {
        normalize_skill(skill): skill
        for skill in job_skills
    }

    matched_keys = (
        set(resume_skill_map)
        .intersection(set(job_skill_map))
    )

    missing_keys = (
        set(job_skill_map)
        - set(resume_skill_map)
    )

    matching_skills = [
        job_skill_map[key]
        for key in job_skill_map
        if key in matched_keys
    ]

    missing_skills = [
        job_skill_map[key]
        for key in job_skill_map
        if key in missing_keys
    ]

    match_score = calculate_match_score(
        cleaned_resume_skills,
        job_skills
    )

    return {
        "match_score": match_score,
        "total_required_skills": len(job_skills),
        "matched_skills_count": len(matching_skills),
        "missing_skills_count": len(missing_skills),
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "job_required_skills": job_skills,
        "explanation": (
            f"Matched {len(matching_skills)} out of "
            f"{len(job_skills)} identified job skills."
        ),
        "notice": (
            "This score represents technical skill overlap "
            "only. It is not a hiring recommendation."
        )
    }
