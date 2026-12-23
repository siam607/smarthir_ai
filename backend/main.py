
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.resume import router as resume_router
from backend.api.matching import router as matching_router


app = FastAPI(
    title="SmartHire AI API",
    description=(
        "An AI-powered Resume Screening "
        "and Job Matching System."
    ),
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "http://127.0.0.1:8080",
        "http://localhost:8080",
        "https://smarthir-frontend.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(resume_router)
app.include_router(matching_router)


@app.get("/", tags=["General"])
def root():
    return {
        "message": "Welcome to SmartHire AI",
        "description": (
            "Resume Screening and Job Matching System"
        ),
        "documentation": "/docs",
        "health_check": "/health",
    }


@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "application": "SmartHire AI",
        "version": "1.0.0",
    }
