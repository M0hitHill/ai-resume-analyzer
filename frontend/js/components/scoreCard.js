export function createScoreCard(score) {
  const numericScore = Number(score);
  const safeScore = Number.isFinite(numericScore)
    ? Math.min(100, Math.max(0, Math.round(numericScore)))
    : "N/A";

  return `
    <div class="result-card score-card">
      <h3>ATS Score</h3>
      <div class="score-badge">${safeScore}${safeScore === "N/A" ? "" : "/100"}</div>
    </div>
  `;
}
