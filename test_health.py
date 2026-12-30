from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'
    assert response.json()['service'] == 'NOVIX API'


def test_openapi_is_available():
    with TestClient(app) as client:
        response = client.get('/openapi.json')
    assert response.status_code == 200
    assert response.json()['info']['title'] == 'NOVIX API'
