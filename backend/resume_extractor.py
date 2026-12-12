
import re
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract readable text from a PDF resume.
    """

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
    """
    Extract basic candidate information from resume text.
    """

    # Email extraction
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    email = email_match.group(0) if email_match else None

    # Phone number extraction
    phone_match = re.search(
        r"(?:\+?88)?01[3-9]\d{8}",
        text.replace("-", "").replace(" ", "")
    )

    phone = phone_match.group(0) if phone_match else None

    # Candidate name extraction (initial heuristic)
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    candidate_name = None

    if lines:
        candidate_name = lines[0]

    return {
        "candidate_name": candidate_name,
        "email": email,
        "phone": phone
    }
