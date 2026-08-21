# SpecPilot API

FastAPI service for the SpecPilot AI workspace.

## Local development

From the repository root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
pytest
uvicorn app.main:app --reload
```

The health endpoint is available at <http://127.0.0.1:8000/health>.
