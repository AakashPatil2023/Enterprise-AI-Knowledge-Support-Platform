from fastapi.testclient import TestClient

from app.main import app
client = TestClient(app)

def test_health_return_200():
    response = client.get("/health")
    assert response.status_code == 200

def test_health_returns_expected_body():
    response = client.get("/health")
    assert response.json() == {"status": "healthy"}

def test_health_includes_request_id_header():
    response = client.get("/health")
    assert "X-Request-ID" in response.headers

def test_index_returns_expected_message():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Enterprise AI Platform API"}
