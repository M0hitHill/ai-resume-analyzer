import { analyzeResume } from "./api/analyzeApi.js";
import { createScoreCard } from "./components/scoreCard.js";
import { createSummaryCard } from "./components/summaryCard.js";
import { createSkillsCard } from "./components/skillsCard.js";
import { createRecommendationsCard } from "./components/recommendationsCard.js";
import { createLoading } from "./components/loading.js";
import { escapeHtml } from "./utils/helpers.js";

const formElement = document.querySelector("#resume-form");
const resultSection = document.querySelector("#result");
const submitButton = formElement.querySelector('button[type="submit"]');
const MAX_FILE_SIZE = 5 * 1024 * 1024;

formElement.addEventListener("submit", async (event) => {
  event.preventDefault();

  const fileInput = formElement.querySelector("#pdf-upload");
  const jobDescriptionInput = formElement.querySelector("#job_description");
  const file = fileInput.files[0];
  const jobDescription = jobDescriptionInput.value.trim();

  if (!file || file.type !== "application/pdf" || !file.name.toLowerCase().endsWith(".pdf")) {
    renderError("Please select a PDF resume.");
    return;
  }
  if (file.size > MAX_FILE_SIZE) {
    renderError("Your PDF must be 5 MB or smaller.");
    return;
  }
  if (jobDescription.length < 50) {
    renderError("Please enter a job description with at least 50 characters.");
    return;
  }

  submitButton.disabled = true;
  submitButton.textContent = "Analyzing...";
  resultSection.innerHTML = createLoading();

  try {
    const data = await analyzeResume(new FormData(formElement));
    renderAnalysis(data);
  } catch (error) {
    renderError(error.message || "Something went wrong while analyzing the resume.");
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Analyze Resume";
  }
});

function renderAnalysis(data) {
  resultSection.innerHTML = [
    createScoreCard(data.ats_score),
    createSummaryCard(data.summary),
    createSkillsCard(data.skills),
    createRecommendationsCard(data.recommendations),
  ].join("");
}

function renderError(message) {
  resultSection.innerHTML = `
    <div class="result-card error-card full-width" role="alert">
      <h2>Unable to analyze resume</h2>
      <p>${escapeHtml(message)}</p>
    </div>
  `;
}
