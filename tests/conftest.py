import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def auth_token(client: TestClient) -> str:
    client.post("/auth/register", json={
        "email": "fixture_user@example.com",
        "password": "testpassword123"
    })
    response = client.post("/auth/login", json={
        "email": "fixture_user@example.com",
        "password": "testpassword123"
    })
    return response.json()["access_token"]


@pytest.fixture(scope="module")
def session_id(client: TestClient, auth_token: str) -> str:
    response = client.post(
        "/chat/session",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    return response.json()["id"]