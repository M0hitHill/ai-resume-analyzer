import { escapeHtml } from "../utils/helpers.js";

export function createRecommendationsCard(recommendations = []) {
  const items = Array.isArray(recommendations) ? recommendations : [];
  const recommendationList = items
    .map((recommendation) => `<li>${escapeHtml(recommendation)}</li>`)
    .join("");

  return `
    <div class="result-card">
      <h2>Recommendations</h2>
      <ul class="recommendation-list">${recommendationList}</ul>
    </div>
  `;
}
