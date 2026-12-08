import pytest
from app import app, somme


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_somme():
    assert somme(2, 3) == 5
    assert somme(-1, 1) == 0


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.get_json()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_add_route(client):
    response = client.get("/add/4/6")
    assert response.status_code == 200
    assert response.get_json()["result"] == 10


def test_route_inconnue(client):
    response = client.get("/inexistant")
    assert response.status_code == 404