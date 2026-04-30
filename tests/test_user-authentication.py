import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

@pytest.fixture
def create_user():
    response = client.post("/api/auth/register", json={
        "email": "testuser@example.com",
        "password": "password123"
    })
    return response.json()


def test_user_registration(create_user):
    assert create_user['email'] == "testuser@example.com"
    assert 'id' in create_user


def test_user_login():
    response = client.post("/api/auth/login", json={
        "email": "testuser@example.com",
        "password": "password123"
    })
    assert response.status_code == 200
    assert 'access_token' in response.json()


def test_protected_route(create_user):
    login_response = client.post("/api/auth/login", json={
        "email": "testuser@example.com",
        "password": "password123"
    })
    token = login_response.json()['access_token']
    protected_response = client.get("/api/protected-route", headers={"Authorization": f"Bearer {token}"})
    assert protected_response.status_code == 200
    assert 'data' in protected_response.json()