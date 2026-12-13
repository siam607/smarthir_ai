
from pydantic import BaseModel, Field


class MatchingRequest(BaseModel):
    resume_skills: list[str]
    job_description: str = Field(min_length=10)


class MatchingResponse(BaseModel):
    match_score: float
    total_required_skills: int
    matched_skills_count: int
    missing_skills_count: int
    matching_skills: list[str]
    missing_skills: list[str]
    job_required_skills: list[str]
    explanation: str
    notice: str


class MLMatchingRequest(BaseModel):
    resume_text: str = Field(min_length=10)
    job_description: str = Field(min_length=10)


class MLMatchingResponse(BaseModel):
    prediction: int
    match_category: str
    confidence: float
    notice: str
