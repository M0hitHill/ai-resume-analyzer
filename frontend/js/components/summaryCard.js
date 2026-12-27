import { escapeHtml } from "../utils/helpers.js";

export function createSummaryCard(summary = "") {
  return `
    <div class="result-card full-width">
      <h2>Summary</h2>
      <p>${escapeHtml(summary)}</p>
    </div>
  `;
}
