
from fastapi import APIRouter, HTTPException

from backend.schemas.matching import (
    MatchingRequest,
    MatchingResponse,
    MLMatchingRequest,
    MLMatchingResponse
)

from backend.services.matching_service import (
    match_resume_with_job
)

from backend.ml.predict import predict_match


router = APIRouter(
    prefix="/api/matching",
    tags=["Job Matching"]
)


@router.post(
    "/analyze",
    response_model=MatchingResponse
)
def analyze_job_match(request: MatchingRequest):

    try:
        return match_resume_with_job(
            resume_skills=request.resume_skills,
            job_description=request.job_description
        )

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


@router.post(
    "/ml-analyze",
    response_model=MLMatchingResponse
)
def analyze_ml_match(request: MLMatchingRequest):

    try:
        return predict_match(
            resume_text=request.resume_text,
            job_description=request.job_description
        )

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except FileNotFoundError:
        raise HTTPException(
            status_code=503,
            detail="ML model is not trained yet."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred during ML prediction."
        )
