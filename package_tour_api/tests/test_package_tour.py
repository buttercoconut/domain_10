# Tests for package tour API
import pytest
from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

# Simple health check test

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# Test creating a package tour

def test_create_package_tour():
    payload = {
        "name": "Test Tour",
        "description": "A test tour",
        "price": 999.99,
        "itineraries": [
            {"day": 1, "activity": "Arrival"},
            {"day": 2, "activity": "Sightseeing"},
        ],
    }
    response = client.post("/package_tours/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Tour"
    assert len(data["itineraries"]) == 2

# Test listing package tours

def test_list_package_tours():
    response = client.get("/package_tours/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
