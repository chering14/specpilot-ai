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
ruff check app tests
uvicorn app.main:app --reload
```

The health endpoint is available at <http://127.0.0.1:8000/health>.

## Current API

- `GET /health` returns service status.
- `POST /api/v1/projects` creates a project.
- `GET /api/v1/projects` lists projects.
- `GET /api/v1/projects/{project_id}` reads one project.
- `PATCH /api/v1/projects/{project_id}` updates a project.
- `DELETE /api/v1/projects/{project_id}` deletes a project.

The default database is a local SQLite file at `backend/specpilot.db`.
Set `DATABASE_URL` in `.env` to use PostgreSQL in a shared environment.
