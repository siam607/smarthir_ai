# AI Usage Documentation

## Project Information

**Project Name:** SmartHire AI – Resume Screening & Job Matching System

**Developer:** Md. Sabbir Ahmed Siam

**Course:** AI & ML Engineer

**Batch:** 07

## 1. Purpose of AI Usage

AI-assisted tools were used during the development of SmartHire AI to support software development, problem-solving, debugging, testing, and documentation.

These tools provided suggestions and technical guidance. The developer reviewed, modified, tested, and integrated the relevant suggestions into the final application.

## 2. AI-Assisted Development Areas

AI tools were used as development assistance in the following areas:

- Project architecture and folder structure planning.
- Python and FastAPI implementation guidance.
- PDF resume text extraction and candidate information parsing.
- Resume and job description skill-matching logic.
- TF-IDF text feature extraction and Logistic Regression implementation.
- Frontend development using HTML, CSS, Bootstrap, and JavaScript.
- Unit testing, debugging, and error resolution.
- Docker and Docker Compose configuration preparation.
- README and project documentation improvement.

## 3. Machine Learning Implementation

SmartHire AI includes an experimental machine learning pipeline developed using:

- TF-IDF for text feature extraction.
- Logistic Regression for binary classification.
- Scikit-learn for model training and evaluation.
- Stratified train-test splitting.
- Five-fold stratified cross-validation.
- Accuracy, Precision, Recall, F1-score, and Confusion Matrix for evaluation.

### Dataset Information

The current demonstration dataset contains 500 synthetic labeled examples:

| Category | Samples |
|---|---:|
| Good Match | 250 |
| Low Match | 250 |
| Total | 500 |

### Model Evaluation Results

Five-fold cross-validation:

| Metric | Result |
|---|---:|
| Accuracy | 90.00% |
| Precision | 91.25% |
| Recall | 88.80% |
| F1-score | 89.86% |

Out-of-fold evaluation:

| Metric | Result |
|---|---:|
| Accuracy | 90.00% |
| Precision | 90.98% |
| Recall | 88.80% |
| F1-score | 89.88% |

**Important Limitation:** The dataset is synthetically generated using predefined templates and labeling rules. These evaluation results measure performance on the demonstration dataset only and do not establish real-world hiring performance or generalization.

Further validation using diverse, independently collected and human-labeled resume and job-description data is necessary.

AI-assisted coding does not replace actual model training, testing, or independent evaluation.

## 4. Human Review and Verification

The developer is responsible for the implementation and verification of the project.

Verification activities include:

- Reviewing and modifying AI-assisted code.
- Running automated tests using Pytest.
- Checking API responses and application functionality.
- Verifying PDF resume extraction.
- Testing keyword-based job matching.
- Testing experimental ML predictions.
- Evaluating model performance using classification metrics.
- Reviewing generated documentation.

The project test suite currently passes 11 automated tests.

## 5. Limitations and Responsible AI

SmartHire AI is an experimental recruitment decision-support application.

- It does not automatically hire, shortlist, or reject candidates.
- Match scores represent technical skill overlap only.
- ML predictions are experimental and based on synthetic demonstration data.
- Model confidence is not equivalent to verified prediction accuracy.
- Human review is required for all recruitment decisions.
- Protected personal attributes should not be used for candidate ranking.
- Resume information should be handled securely and only for its intended purpose.
- The system should not be considered a replacement for professional recruitment judgment.

## 6. Transparency Statement

AI-assisted tools supported selected parts of the software development process, including coding guidance, debugging, testing support, and documentation.

The developer remains responsible for the project's architecture, implementation, testing, evaluation, and final deliverables.

The limitations of the machine learning model and synthetic dataset are explicitly documented to promote transparency and responsible use of AI.