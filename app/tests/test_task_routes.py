import pytest
from unittest.mock import patch, MagicMock
from app.routes.tasks_routes import tasks_bp
from flask import Flask
from bson import ObjectId
from app import mongo


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(tasks_bp, url_prefix="/tasks")
    with app.test_client() as client:
        yield client

def test_create_task(client):
    mock_data = {
        "title": "Task 1",
        "description": "Mocked task",
        "assigned_to": "tester",
        "due_date": "2025-08-10"
    }

    inserted_id = ObjectId()
    mock_insert_result = MagicMock() ##simula el ID que MongoDB asignaría
    mock_insert_result.inserted_id = inserted_id ##simular el resultado de insert_one() 

    mock_task = {**mock_data, "_id": inserted_id}

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.insert_one.return_value = mock_insert_result
        mock_mongo.db.tasks.find_one.return_value = mock_task

        response = client.post("/tasks", json=mock_data)##simula peticion post con mockdata
        data = response.get_json()

        assert response.status_code == 201
        assert data["title"] == "Task 1"
        assert data["description"] == "Mocked task"

def test_get_tasks(client):
    mock_tasks = [
        {
            "_id": ObjectId(), 
            "title": "Task 1", 
            "description": "desc", 
            "assigned_to": "test", 
            "due_date": "2025-08-10"},
        {
            "_id": ObjectId(), 
            "title": "Task 2", 
            "description": "desc", 
            "assigned_to": "test", 
            "due_date": "2025-08-10"},
    ]

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.find.return_value = mock_tasks

        response = client.get("/tasks")
        data = response.get_json()

        assert response.status_code == 200
        assert len(data) == 2
        assert data[0]["title"] == "Task 1"
        assert data[1]["title"] == "Task 2"

def test_get_task_by_id(client):
    task_id = ObjectId()
    mock_task = {"_id": task_id, "title": "Task by ID"}

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.find_one.return_value = mock_task

        response = client.get(f"/tasks/{task_id}")
        data = response.get_json()

        assert response.status_code == 200
        assert data["id"] == str(task_id)
        assert data["title"] == "Task by ID"

def test_update_task(client):
    task_id = ObjectId()
    update_data = {
        "title": "Updated",
        "description": "Updated desc",
        "assigned_to": "admin",
        "due_date": "2025-08-20",
        "status": "in_progress"
    }

    mock_result = MagicMock()
    mock_result.matched_count = 1

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.update_one.return_value = mock_result

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        assert response.get_json() == {"message": "Task updated"}

def test_patch_task(client):
    task_id = ObjectId()
    patch_data = {"status": "completed"}

    mock_result = MagicMock()
    mock_result.matched_count = 1

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.update_one.return_value = mock_result

        response = client.patch(f"/tasks/{task_id}", json=patch_data)

        assert response.status_code == 200
        assert response.get_json() == {"message": "Task partially updated"}

def test_delete_task(client):
    task_id = ObjectId()
    mock_result = MagicMock()
    mock_result.deleted_count = 1

    with patch("app.routes.tasks_routes.mongo") as mock_mongo:
        mock_mongo.db.tasks.delete_one.return_value = mock_result

        response = client.delete(f"/tasks/{task_id}")

        assert response.status_code == 200
        assert response.get_json() == {"message": "Task deleted"}

def test_get_tasks_by_status(client, mocker):
    mock_tasks = [{
        "_id": ObjectId(),
        "title": "Título de prueba",
        "description": "Descripción de prueba",
        "status": "completed",
        "assigned_to": "usuario@example.com",
        "due_date": "2025-08-15",
        "created_at": "2025-08-06T12:00:00"
    }]
    mock_mongo = mocker.patch("app.routes.tasks_routes.mongo", autospec=True)

    mock_mongo.db.tasks.find.return_value = mock_tasks

    response = client.get("/tasks/status/completed")

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert data[0]["title"] == "Título de prueba"
    assert data[0]["status"] == "completed"

def test_schedule_task_endpoint(client):
    task_id = ObjectId()
    mock_apply = MagicMock()

    with patch("app.services.task_scheduler.send_due_date_notification.apply_async", new=mock_apply):
        response = client.post(f"/tasks/{task_id}/scheduled", json={"delay": 10})
        assert response.status_code == 200
        mock_apply.assert_called_once()

def test_schedule_report(client):
    mock_delay = MagicMock()

    with patch("app.services.task_scheduler.process_report.delay", new=mock_delay):
        response = client.post("/tasks/schedule-report")
        assert response.status_code == 200
        mock_delay.assert_called_once()
