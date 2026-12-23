
from pathlib import Path
import random

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_PATH = BASE_DIR / "data" / "raw" / "resume_job_matches_500.csv"

random.seed(42)

JOB_PROFILES = {
    "Python Backend": {
        "required": ["Python", "FastAPI", "SQL", "REST API"],
        "related": ["Django", "PostgreSQL", "Docker", "Git", "Redis"],
        "other": ["React", "Photoshop", "Java", "Excel"],
        "title": "Python Backend Developer",
    },
    "Machine Learning": {
        "required": ["Python", "Machine Learning", "Scikit-learn", "Pandas"],
        "related": ["NumPy", "TensorFlow", "PyTorch", "NLP", "Deep Learning"],
        "other": ["PHP", "Photoshop", "Kotlin", "Cisco"],
        "title": "Machine Learning Engineer",
    },
    "Data Science": {
        "required": ["Python", "SQL", "Statistics", "Data Analysis"],
        "related": ["Pandas", "NumPy", "Power BI", "Scikit-learn", "Excel"],
        "other": ["Android", "Laravel", "Networking", "Figma"],
        "title": "Data Scientist",
    },
    "Frontend": {
        "required": ["HTML", "CSS", "JavaScript", "React"],
        "related": ["TypeScript", "Bootstrap", "Next.js", "Git", "Responsive Design"],
        "other": ["TensorFlow", "Cisco", "Java", "Linux Administration"],
        "title": "Frontend Developer",
    },
    "Java Development": {
        "required": ["Java", "Spring Boot", "SQL", "REST API"],
        "related": ["Hibernate", "Maven", "Microservices", "Git", "JUnit"],
        "other": ["React", "Photoshop", "Python", "Kotlin"],
        "title": "Java Developer",
    },
    "Networking": {
        "required": ["TCP/IP", "Routing", "Switching", "DNS"],
        "related": ["DHCP", "VLAN", "Cisco", "Firewall", "Linux"],
        "other": ["React", "TensorFlow", "Java", "Photoshop"],
        "title": "Network Engineer",
    },
    "Database": {
        "required": ["SQL", "Database Design", "MySQL", "PostgreSQL"],
        "related": ["Oracle", "MongoDB", "Database Administration", "Backup", "Indexing"],
        "other": ["Photoshop", "React", "Cisco", "Android"],
        "title": "Database Administrator",
    },
    "Cloud DevOps": {
        "required": ["Docker", "Kubernetes", "AWS", "Linux"],
        "related": ["Terraform", "CI/CD", "Jenkins", "Azure", "Git"],
        "other": ["Photoshop", "PHP", "React", "Excel"],
        "title": "Cloud DevOps Engineer",
    },
    "Mobile Development": {
        "required": ["Kotlin", "Android", "Firebase", "Java"],
        "related": ["Flutter", "Dart", "REST API", "Git", "SQLite"],
        "other": ["Cisco", "TensorFlow", "Photoshop", "Power BI"],
        "title": "Mobile App Developer",
    },
    "Cybersecurity": {
        "required": ["Network Security", "Linux", "Firewall", "TCP/IP"],
        "related": ["SIEM", "Penetration Testing", "Vulnerability Assessment", "Python", "Wireshark"],
        "other": ["React", "Photoshop", "Kotlin", "Power BI"],
        "title": "Cybersecurity Analyst",
    },
}

RESUME_TEMPLATES = [
    "Professional with hands-on experience in {skills}.",
    "Experienced candidate skilled in {skills}, with practical project experience.",
    "Technical background includes {skills}. Worked on academic and personal projects.",
    "Developed practical knowledge of {skills} through training and project work.",
    "Candidate with technical experience in {skills} and problem-solving abilities.",
]

JOB_TEMPLATES = [
    "We are hiring a {title}. Required skills include {skills}.",
    "Looking for a {title} with experience in {skills}.",
    "The candidate should demonstrate practical knowledge of {skills} for the {title} role.",
    "Our team needs a {title}. Applicants must have skills in {skills}.",
    "Job responsibilities require proficiency in {skills}. Position: {title}.",
]


def choose_resume_skills(profile, label):
    required = profile["required"]
    related = profile["related"]
    other = profile["other"]

    if label == 1:
        selected_required = random.sample(
            required,
            random.randint(len(required) - 1, len(required))
        )
        selected_related = random.sample(related, random.randint(1, 3))
        selected = selected_required + selected_related
    else:
        selected_required = random.sample(required, random.randint(0, 1))
        selected_other = random.sample(other, random.randint(2, 4))
        selected_related = random.sample(related, random.randint(0, 1))
        selected = selected_required + selected_other + selected_related

    random.shuffle(selected)
    return selected


def create_job_description(profile):
    required = profile["required"]
    related = profile["related"]

    extra = random.sample(related, 2)
    all_required = required + extra
    random.shuffle(all_required)

    template = random.choice(JOB_TEMPLATES)

    return template.format(
        title=profile["title"],
        skills=", ".join(all_required)
    )


def create_resume_text(skills):
    template = random.choice(RESUME_TEMPLATES)

    education = random.choice([
        "Bachelor degree in Computer Science.",
        "Diploma in Computer Engineering.",
        "Academic background in Information Technology.",
        "Computer Science graduate with project experience.",
    ])

    experience = random.choice([
        "Completed academic and personal projects.",
        "Worked on practical technical assignments.",
        "Built projects and improved technical skills.",
        "Completed technical training and hands-on tasks.",
    ])

    return (
        template.format(skills=", ".join(skills))
        + " "
        + education
        + " "
        + experience
    )


def generate_dataset():
    rows = []
    seen = set()

    profiles = list(JOB_PROFILES.values())
    attempts = 0
    max_attempts = 20000

    positive_count = 0
    negative_count = 0

    while len(rows) < 500 and attempts < max_attempts:
        attempts += 1

        label = 1 if positive_count < 250 else 0
        profile = random.choice(profiles)

        resume_skills = choose_resume_skills(profile, label)
        resume_text = create_resume_text(resume_skills)
        job_description = create_job_description(profile)

        key = (resume_text, job_description)

        if key in seen:
            continue

        seen.add(key)

        rows.append({
            "resume_text": resume_text,
            "job_description": job_description,
            "label": label,
        })

        if label == 1:
            positive_count += 1
        else:
            negative_count += 1

    if len(rows) != 500:
        raise RuntimeError(
            f"Could only generate {len(rows)} unique samples."
        )

    df = pd.DataFrame(rows)
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    print("Dataset generation completed.")
    print(f"Total samples: {len(df)}")
    print("\nLabel distribution:")
    print(df["label"].value_counts().sort_index())
    print(f"\nSaved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_dataset()
