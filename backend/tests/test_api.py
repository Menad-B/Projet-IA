"""Tests pour l'API backend."""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test du endpoint /api/health."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"


def test_get_teams():
    """Test du endpoint /api/teams."""
    response = client.get("/api/teams/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_predictions():
    """Test du endpoint /api/predictions."""
    response = client.get("/api/predictions/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_stats():
    """Test du endpoint /api/stats."""
    response = client.get("/api/stats/")
    assert response.status_code == 200
    data = response.json()
    assert "total_teams" in data
    assert "model_version" in data
