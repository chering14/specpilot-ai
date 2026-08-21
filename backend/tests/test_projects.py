from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.database import Database
from app.main import create_app


@pytest.fixture()
def client(tmp_path) -> Iterator[TestClient]:
    database = Database(f"sqlite:///{tmp_path / 'test.db'}")
    application: FastAPI = create_app(database=database)
    with TestClient(application) as test_client:
        yield test_client
    database.dispose()


def test_create_project_returns_persisted_project(client: TestClient) -> None:
    response = client.post(
        "/api/v1/projects",
        json={
            "name": "  SpecPilot  ",
            "description": "Traceable requirement analysis",
            "repository_url": "https://github.com/chering14/specpilot-ai",
        },
    )

    assert response.status_code == 201
    project = response.json()
    assert project["name"] == "SpecPilot"
    assert project["description"] == "Traceable requirement analysis"
    assert project["repository_url"] == "https://github.com/chering14/specpilot-ai"
    assert project["status"] == "active"
    assert project["id"]

    persisted = client.get(f"/api/v1/projects/{project['id']}")
    assert persisted.status_code == 200
    assert persisted.json()["id"] == project["id"]


def test_list_update_and_delete_project(client: TestClient) -> None:
    created = client.post("/api/v1/projects", json={"name": "First project"})
    project_id = created.json()["id"]

    updated = client.patch(
        f"/api/v1/projects/{project_id}",
        json={"name": "Updated project", "description": "New scope"},
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Updated project"

    listed = client.get("/api/v1/projects")
    assert listed.status_code == 200
    assert [project["id"] for project in listed.json()] == [project_id]

    deleted = client.delete(f"/api/v1/projects/{project_id}")
    assert deleted.status_code == 204
    assert client.get(f"/api/v1/projects/{project_id}").status_code == 404


def test_project_validation_and_not_found_errors(client: TestClient) -> None:
    invalid = client.post("/api/v1/projects", json={"name": "   "})
    assert invalid.status_code == 422
    assert invalid.json()["error"]["code"] == "VALIDATION_ERROR"

    missing = client.get("/api/v1/projects/does-not-exist")
    assert missing.status_code == 404
    assert missing.json() == {
        "error": {
            "code": "HTTP_404",
            "message": "Project not found",
        }
    }
