import { API_CONFIG } from "../config/api.js";

export async function analyzeResume(formData) {
  const response = await fetch(
    `${API_CONFIG.BASE_URL}${API_CONFIG.ENDPOINTS.ANALYZE}`,
    {
      method: "POST",
      body: formData,
    },
  );

  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(data.detail || data.error || "Failed to analyze resume.");
  }

  return data;
}
