from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes.analyze_route import router

app = FastAPI(
    title="ResumeIQ API",
    description="AI-assisted resume analysis against a job description.",
    version="0.1.0",
)

# Local development origins. Add your deployed frontend origin before deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
