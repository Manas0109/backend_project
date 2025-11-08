# Backend Project

Minimal Python backend skeleton using FastAPI.

Structure:

- app/: application package
- tests/: unit tests
- requirements.txt: pinned dependencies
- Dockerfile: optional containerization

Quick start:

1. Create a virtualenv: python -m venv .venv
2. Activate it: .\.venv\Scripts\Activate.ps1
3. Install deps: pip install -r requirements.txt
4. Run: uvicorn app.main:app --reload
