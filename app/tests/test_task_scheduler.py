# tests/test_task_scheduler.py

import pytest
from unittest.mock import patch
from app import create_app
# from app.extensions import mongo


@pytest.fixture
def app():
    app = create_app(config_class='flask_tasks.config_test.TestConfig')
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@patch("flask_tasks.tasks.scheduler.mongo")
def test_get_pending_tasks(mock_mongo, client):
    # Simula respuesta del find()
    mock_mongo.db.tasks.find.return_value = [
        {"_id": "abc123", "title": "Mock Task", "status": "pending"}
    ]

    response = client.get("/tasks/pending")  # Cambia la URL si es distinta
    assert response.status_code == 200
    assert {"_id": "abc123", "title": "Mock Task", "status": "pending"} in response.get_json()
