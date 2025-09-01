from datetime import datetime

def task_to_json(task):
    allowed_status = {"pending", "in_progress", "completed"}
    status = task.get("status", "pending")
    if status not in allowed_status:
        status = "pending"
    return {
        "id": str(task["_id"]),
        "title": task["title"],
        "description": task.get("description"),
        "status": status,
        "assigned_to": task.get("assigned_to"),
        "due_date": task.get("due_date"),
        "created_at": task.get("created_at")
    }
