import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_add_integers():
    response = client.get("/add?a=2&b=3")
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_add_decimals():
    response = client.get("/add?a=1.5&b=2.5")
    assert response.status_code == 200
    assert response.json() == {"result": 4.0}


def test_add_negatives():
    response = client.get("/add?a=-1.5&b=0.5")
    assert response.status_code == 200
    assert response.json() == {"result": -1.0}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_missing_param():
    response = client.get("/add?a=1")
    assert response.status_code == 422


def test_add_non_numeric_param():
    response = client.get("/add?a=foo&b=2")
    assert response.status_code == 422
