# ResumeIQ — AI Resume Analyzer

ResumeIQ is a learning project that compares a text-based PDF resume with a job description and uses Google Gemini to generate structured feedback.

> **Project status:** Early development. The API and interface are implemented, but this repository does not yet include automated tests, a hosted demo, OCR for scanned PDFs, authentication, or persistent analysis history. Review the limitations below before using it with real personal data.

## What it currently does

- Accepts a PDF resume and a job description.
- Extracts selectable text from the PDF with PyMuPDF.
- Sends the extracted text and job description to Google Gemini.
- Requests an ATS-style score, summary, technical and soft skills, matched/missing skills, experience details, and recommendations.
- Displays the score, summary, skills, and recommendations in a browser interface.
- Deletes the temporary uploaded PDF after processing.

The ATS score is an AI-generated estimate for guidance. It is **not** a real ATS result, hiring decision, or guarantee of interview selection.

## Tech stack

| Layer | Technology |
|---|---|
| Backend API | Python, FastAPI, Uvicorn |
| PDF text extraction | PyMuPDF |
| AI | Google Gemini API (`google-genai`) |
| Configuration | `python-dotenv` |
| Frontend | HTML, CSS, Vanilla JavaScript (ES modules) |

## Repository structure

```text
ai-resume-analyzer/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/
│   │   ├── services/
│   │   └── prompts/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── js/
│   │   ├── api/
│   │   ├── components/
│   │   ├── config/
│   │   ├── state/
│   │   └── utils/
│   └── styles/
├── .gitignore
└── README.md
```

## Run locally

### Requirements

- Python 3.10 or newer
- A Google Gemini API key
- A modern browser
- VS Code Live Server (or another local static server) for the frontend

### Set up the backend

From the repository root:

```bash
python -m venv .venv
```

Activate the environment:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

Create `backend/.env` using `backend/.env.example` and add your API key:

```env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Never commit your real API key or any uploaded resumes.

Start the API from the repository root:

```bash
uvicorn backend.app.main:app --reload
```

The API runs at `http://127.0.0.1:8000`.

- Health check: `GET http://127.0.0.1:8000/health`
- Interactive API docs: `http://127.0.0.1:8000/docs`
- Resume analysis: `POST http://127.0.0.1:8000/analyze` (multipart form fields: `resume` and `job_description`)

### Run the frontend

Open `frontend/index.html` using VS Code Live Server. The development frontend is configured to call `http://127.0.0.1:8000`.

For a different API host, set `globalThis.RESUMEIQ_API_URL` before the frontend modules load, or update `frontend/js/config/api.js` for your deployment.

## Current input constraints

- PDF files only.
- Maximum PDF size: 5 MB.
- Job description: 50–10,000 characters at the API layer.
- The PDF must contain selectable text. Scanned image-only PDFs are not supported because OCR has not been implemented.
- Password-protected or unreadable PDFs are rejected.

## Privacy and security notes

- The uploaded PDF is written to a unique temporary file and removed after analysis.
- Resume text and the job description are sent to the configured Google Gemini API for processing. Do not upload sensitive documents unless you understand and accept the provider's data handling terms.
- Keep `GOOGLE_API_KEY` in a local environment file. Do not expose it in frontend JavaScript.
- The API currently has no authentication, rate limiting, or production deployment configuration. Do not expose this development server publicly as-is.

## Known limitations / roadmap

- [ ] Automated backend and frontend tests
- [ ] OCR support for scanned resumes
- [ ] Better structured validation of AI output
- [ ] Rate limiting and authentication before public deployment
- [ ] Persistent user accounts and analysis history
- [ ] Deployment configuration and a live demo
- [ ] Screenshots and a walkthrough video
- [ ] Accessibility and browser compatibility review

## Contributing

Issues and pull requests are welcome. Please describe the change, steps to reproduce any bug, and relevant test results.

## Author

**Mohit Hill**

- GitHub: [@M0hitHill](https://github.com/M0hitHill)
- LinkedIn: Add your public LinkedIn profile URL here.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
