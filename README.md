
# SmartHire AI
### AI-Powered Resume Screening & Job Matching System

SmartHire AI is an AI & ML Engineering project designed to analyze PDF resumes, extract candidate information, and evaluate technical skill compatibility with job descriptions.

## Features

- PDF resume upload and text extraction
- Candidate information extraction
- Skills, education, and experience display
- Keyword-based job matching
- Matched and missing skill identification
- Explainable technical skill match score
- Experimental ML-based job matching prediction
- Model evaluation using classification metrics
- REST API built with FastAPI
- Responsive frontend using HTML, CSS, Bootstrap, and JavaScript
- Docker and Docker Compose configuration

## Technology Stack

**Backend**
- Python
- FastAPI
- PyMuPDF

**Machine Learning**
- Scikit-learn
- TF-IDF
- Logistic Regression
- Pandas and NumPy

**Frontend**
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

**Deployment**
- Docker
- Docker Compose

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
│   └── processed/
├── frontend/
│   ├── css/
│   ├── js/
│   └── index.html
├── models/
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
git clone https://github.com/siam607/smarthire_ai.git
cd smarthire_ai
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
uvicorn backend.main:app --reload
```

Backend:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Start Frontend

Open another terminal:

```bash
python -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

Frontend:

http://127.0.0.1:5500/index.html

## Machine Learning

The experimental ML pipeline uses:

- TF-IDF text vectorization
- Logistic Regression classification
- Training and testing split
- Accuracy, Precision, Recall, F1-score
- Confusion Matrix

The current demonstration dataset contains 24 synthetic labeled examples. Initial evaluation produced an F1-score of 0.00 on the held-out test split. Therefore, the model is experimental and is not suitable for real-world hiring decisions.

Model confidence must not be interpreted as prediction accuracy.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/api/resumes/analyze` | Analyze PDF resume |
| POST | `/api/matching/analyze` | Keyword-based matching |
| POST | `/api/matching/ml-analyze` | Experimental ML prediction |

## Docker

Docker configuration is included.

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

Run the test suite:

```bash
python -m pytest tests/ -v
```

## Responsible Use

SmartHire AI is an experimental decision-support tool.

- It does not make automated hiring or rejection decisions.
- Match scores represent technical skill overlap.
- ML predictions are experimental.
- Human review is required for all recruitment decisions.
- The demonstration dataset is synthetic and limited.

## Author

**Md. Sabbir Ahmed Siam**

AI & ML Engineer

GitHub: https://github.com/siam607

Email: eng.sabbirahmedsiam@gmail.com

## Project Status

Developed as an individual AI & ML Engineering capstone project.
