from datetime import datetime

def task_to_json(task):
    return {
        "id": str(task["_id"]),
        "title": task["title"],
        "description": task.get("description"),
        "status": task.get("status", "pending"),
        "assigned_to": task.get("assigned_to"),
        "due_date": task.get("due_date"),
        "created_at": task.get("created_at")
    }
