const configuredBaseUrl = globalThis.RESUMEIQ_API_URL;

export const API_CONFIG = {
  BASE_URL: configuredBaseUrl || "http://127.0.0.1:8000",
  ENDPOINTS: {
    ANALYZE: "/analyze",
  },
};
