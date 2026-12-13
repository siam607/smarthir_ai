
from fastapi import APIRouter, HTTPException

from backend.schemas.matching import (
    MatchingRequest,
    MatchingResponse
)

from backend.services.matching_service import (
    match_resume_with_job
)


router = APIRouter(
    prefix="/api/matching",
    tags=["Job Matching"]
)


@router.post(
    "/analyze",
    response_model=MatchingResponse
)
def analyze_job_match(
    request: MatchingRequest
):

    try:
        result = match_resume_with_job(
            resume_skills=request.resume_skills,
            job_description=request.job_description
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred during matching."
        )
