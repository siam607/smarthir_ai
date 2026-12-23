# SmartHire AI
### AI-Powered Resume Screening & Job Matching System

SmartHire AI is an AI & ML Engineering capstone project designed to analyze PDF resumes, extract candidate information, and evaluate technical skill compatibility with job descriptions using keyword-based matching and experimental machine learning.

## Features

- PDF resume upload and text extraction (maximum 5 MB)
- Candidate name, email, and phone extraction
- Skills, education, and experience extraction
- Keyword-based job matching
- Matched and missing skill identification
- Explainable technical skill match score
- Experimental ML-based job compatibility classification
- Model evaluation using classification metrics
- REST API built with FastAPI
- Responsive frontend using HTML, CSS, Bootstrap, and JavaScript
- Docker and Docker Compose configuration
- Automated backend tests using Pytest

## Technology Stack

**Backend**
- Python
- FastAPI
- PyMuPDF
- Pydantic

**Machine Learning**
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Pandas
- NumPy
- Joblib

**Frontend**
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

**Deployment & Testing**
- Docker
- Docker Compose
- Pytest
- Git and GitHub

## Project Structure

```text
smarthire_ai/
├── backend/
│   ├── api/
│   ├── ml/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── data/
│   ├── raw/
│   │   ├── resume_job_matches.csv
│   │   └── resume_job_matches_500.csv
│   └── processed/
├── frontend/
│   ├── css/
│   ├── js/
│   └── index.html
├── models/
│   └── resume_job_matcher.joblib
├── tests/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── requirements.txt
├── README.md
└── ai_usage.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/siam607/smarthir_ai.git
cd smarthir_ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

### Start Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Start Frontend

Open another terminal and run:

```bash
python -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

Frontend:

http://127.0.0.1:5500/index.html

## Machine Learning Pipeline

The experimental machine learning pipeline consists of:

1. Resume and job description text preprocessing.
2. TF-IDF feature extraction using unigram and bigram features.
3. Logistic Regression classification.
4. Model training using a stratified train-test split.
5. Five-fold stratified cross-validation.
6. Evaluation using Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

### Dataset

The current demonstration dataset contains **500 synthetic labeled examples**:

| Category | Samples |
|---|---:|
| Good Match | 250 |
| Low Match | 250 |
| Total | 500 |

### Model Evaluation Results

Five-fold cross-validation results:

| Metric | Score |
|---|---:|
| Accuracy | 90.00% |
| Precision | 91.25% |
| Recall | 88.80% |
| F1-score | 89.86% |

Out-of-fold evaluation:

| Metric | Score |
|---|---:|
| Accuracy | 90.00% |
| Precision | 90.98% |
| Recall | 88.80% |
| F1-score | 89.88% |

### Confusion Matrix

```text
                 Predicted
                 Low   Good

Actual Low       228    22
Actual Good       28   222
```

**Important:** These results are based on a synthetic demonstration dataset. They do not establish real-world hiring performance or generalization. Independent evaluation using diverse, human-labeled resume and job-description data is required.

ML confidence represents the model's estimated probability, not verified prediction accuracy.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/api/resumes/analyze` | Analyze PDF resume |
| POST | `/api/matching/analyze` | Keyword-based matching |
| POST | `/api/matching/ml-analyze` | Experimental ML prediction |

## Docker

Docker and Docker Compose configuration are included.

After installing Docker Desktop, run:

```bash
docker compose up --build
```

Frontend:

http://localhost:8080

Backend:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

## Testing

Run the automated test suite:

```bash
python -m pytest tests/ -v
```

**Latest test result: 11 tests passed.**

## Responsible Use and Limitations

SmartHire AI is an experimental decision-support tool.

- It does not make automated hiring or rejection decisions.
- Match scores represent technical skill overlap.
- ML predictions are experimental and based on synthetic data.
- Model confidence must not be interpreted as verified accuracy.
- Human review is required for all recruitment decisions.
- Real-world performance requires further evaluation with independently labeled data.

## Author

**Md. Sabbir Ahmed Siam**

AI & ML Engineer

GitHub: https://github.com/siam607

Email: eng.sabbirahmedsiam@gmail.com

Contact Number: +8801795-371990 (Whatsapp)

## Project Status

Developed as an individual AI & ML Engineering capstone project.