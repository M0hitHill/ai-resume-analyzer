import { escapeHtml } from "../utils/helpers.js";

export function createSkillsCard(skills = {}) {
  const technicalSkills = Array.isArray(skills.technical_skills)
    ? skills.technical_skills
    : [];
  const softSkills = Array.isArray(skills.soft_skills)
    ? skills.soft_skills
    : [];

  const renderTags = (items, className = "") =>
    items.map((skill) => `<span class="tag ${className}">${escapeHtml(skill)}</span>`).join("");

  return `
    <div class="result-card">
      <h2>Technical Skills</h2>
      <div class="tag-container">${renderTags(technicalSkills)}</div>
      <h2 class="soft-skills-title">Soft Skills</h2>
      <div class="tag-container">${renderTags(softSkills, "soft-tag")}</div>
    </div>
  `;
}
