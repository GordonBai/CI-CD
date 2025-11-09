import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.testing = True
    with app.test_client() as client:
        yield client


def test_health_check(client):
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_greet(client):
    response = client.get("/greet/Ada")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Ada!"}

