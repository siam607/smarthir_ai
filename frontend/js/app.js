
const API_BASE = "https://smarthir-ai.onrender.com";

let resumeData = null;

const resumeFile = document.getElementById("resumeFile");
const uploadBtn = document.getElementById("uploadBtn");
const matchBtn = document.getElementById("matchBtn");
const mlBtn = document.getElementById("mlBtn");
const jobDescription = document.getElementById("jobDescription");

const uploadStatus = document.getElementById("uploadStatus");
const candidateInfo = document.getElementById("candidateInfo");
const matchStatus = document.getElementById("matchStatus");
const matchResults = document.getElementById("matchResults");
const mlResults = document.getElementById("mlResults");


function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[char]);
}


function showMessage(element, message, type = "info") {
    element.innerHTML = `
        <div class="alert alert-${type}">
            ${message}
        </div>
    `;
}


// Display separate skill tags
function displayList(items, extraClass = "") {
    if (!Array.isArray(items) || items.length === 0) {
        return "<span class='text-muted'>Not identified</span>";
    }

    return `
        <div class="skill-list">
            ${items.map(item => `
                <span class="skill-tag ${extraClass}">
                    ${escapeHTML(item)}
                </span>
            `).join("\n")}
        </div>
    `;
}


// Format education and experience fields
function formatValue(value) {
    if (Array.isArray(value)) {
        return value.map(formatValue).join(", ");
    }

    if (value !== null && typeof value === "object") {
        return Object.entries(value)
            .map(([key, val]) => `
                <div class="record-field">
                    <strong>${escapeHTML(
                        key.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase())
                    )}:</strong>
                    ${val === null || val === ""
                        ? "Not identified"
                        : formatValue(val)}
                </div>
            `)
            .join("");
    }

    return escapeHTML(value);
}


function formatRecords(items) {
    if (!Array.isArray(items) || items.length === 0) {
        return "<span class='text-muted'>Not identified</span>";
    }

    return items.map(item => `
        <div class="record-card">
            ${formatValue(item)}
        </div>
    `).join("");
}


// Display candidate information
function displayCandidate(info) {
    const skills = info.skills || [];
    const education = info.education || [];
    const experience = info.experience || [];

    candidateInfo.innerHTML = `
        <div class="info-item">
            <div class="info-label">Candidate Name</div>
            <div class="info-value">
                ${escapeHTML(info.candidate_name || info.name || "Not identified")}
            </div>
        </div>

        <div class="info-item">
            <div class="info-label">Email</div>
            <div class="info-value">
                ${escapeHTML(info.email || "Not identified")}
            </div>
        </div>

        <div class="info-item">
            <div class="info-label">Phone</div>
            <div class="info-value">
                ${escapeHTML(info.phone || "Not identified")}
            </div>
        </div>

        <div class="info-item">
            <div class="info-label">Skills</div>
            <div class="mt-2">
                ${displayList(skills)}
            </div>
        </div>

        <div class="info-item">
            <div class="info-label">Education</div>
            <div class="info-value">
                ${formatRecords(education)}
            </div>
        </div>

        <div class="info-item">
            <div class="info-label">Experience</div>
            <div class="info-value">
                ${formatRecords(experience)}
            </div>
        </div>
    `;
}


// Resume upload and analysis
uploadBtn.addEventListener("click", async () => {
    const file = resumeFile.files[0];

    if (!file) {
        showMessage(uploadStatus, "Please select a PDF resume first.", "warning");
        return;
    }

    if (
        file.type !== "application/pdf" &&
        !file.name.toLowerCase().endsWith(".pdf")
    ) {
        showMessage(uploadStatus, "Only PDF files are allowed.", "danger");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadBtn.textContent = "Analyzing...";

    try {
        const response = await fetch(`${API_BASE}/api/resumes/analyze`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Resume analysis failed.");
        }

        resumeData = data;

        displayCandidate(data.candidate_information || {});

        showMessage(
            uploadStatus,
            "Resume analyzed successfully!",
            "success"
        );

        matchBtn.disabled = false;
        mlBtn.disabled = false;

    } catch (error) {
        showMessage(uploadStatus, escapeHTML(error.message), "danger");
    } finally {
        uploadBtn.disabled = false;
        uploadBtn.textContent = "Analyze Resume";
    }
});


// Keyword-based job matching
matchBtn.addEventListener("click", async () => {
    if (!resumeData) {
        showMessage(matchStatus, "Please upload a resume first.", "warning");
        return;
    }

    const description = jobDescription.value.trim();

    if (description.length < 10) {
        showMessage(matchStatus, "Please enter a valid job description.", "warning");
        return;
    }

    const skills = resumeData.candidate_information?.skills || [];

    if (!skills.length) {
        showMessage(
            matchStatus,
            "No skills were extracted from this resume.",
            "warning"
        );
        return;
    }

    matchBtn.disabled = true;
    matchBtn.textContent = "Analyzing...";

    try {
        const response = await fetch(`${API_BASE}/api/matching/analyze`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                resume_skills: skills,
                job_description: description
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Job matching failed.");
        }

        matchResults.innerHTML = `
            <div class="score-circle">
                <div class="score-number">
                    ${escapeHTML(data.match_score)}%
                </div>
                <small>Match Score</small>
            </div>

            <div class="row text-center mb-4">
                <div class="col-4">
                    <h4>${escapeHTML(data.total_required_skills)}</h4>
                    <small class="text-muted">Required</small>
                </div>

                <div class="col-4">
                    <h4 class="text-success">
                        ${escapeHTML(data.matched_skills_count)}
                    </h4>
                    <small class="text-muted">Matched</small>
                </div>

                <div class="col-4">
                    <h4 class="text-danger">
                        ${escapeHTML(data.missing_skills_count)}
                    </h4>
                    <small class="text-muted">Missing</small>
                </div>
            </div>

            <h6>Matching Skills</h6>
            <div class="mb-3">
                ${displayList(data.matching_skills)}
            </div>

            <h6>Missing Skills</h6>
            <div class="mb-3">
                ${displayList(data.missing_skills, "skill-missing")}
            </div>

            <p class="text-muted small">
                ${escapeHTML(data.explanation)}
            </p>

            <div class="alert alert-warning small mb-0">
                ${escapeHTML(data.notice)}
            </div>
        `;

        showMessage(
            matchStatus,
            "Job matching completed successfully.",
            "success"
        );

    } catch (error) {
        showMessage(matchStatus, escapeHTML(error.message), "danger");
    } finally {
        matchBtn.disabled = false;
        matchBtn.textContent = "Analyze Job Match";
    }
});


// Machine learning prediction
mlBtn.addEventListener("click", async () => {
    if (!resumeData) {
        showMessage(mlResults, "Please upload a resume first.", "warning");
        return;
    }

    const description = jobDescription.value.trim();

    if (description.length < 10) {
        showMessage(mlResults, "Please enter a valid job description.", "warning");
        return;
    }

    mlBtn.disabled = true;
    mlBtn.textContent = "Predicting...";

    try {
        const response = await fetch(`${API_BASE}/api/matching/ml-analyze`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                resume_text: resumeData.extracted_text,
                job_description: description
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "ML prediction failed.");
        }

        mlResults.innerHTML = `
            <div class="alert alert-info">
                <h5>${escapeHTML(data.match_category)}</h5>

                <p class="mb-1">
                    Prediction: ${escapeHTML(data.prediction)}
                </p>

                <p class="mb-1">
                    Model Confidence: ${escapeHTML(data.confidence)}%
                </p>

                <small>${escapeHTML(data.notice)}</small>
            </div>
        `;

    } catch (error) {
        showMessage(mlResults, escapeHTML(error.message), "danger");
    } finally {
        mlBtn.disabled = false;
        mlBtn.textContent = "Run ML Prediction";
    }
});
