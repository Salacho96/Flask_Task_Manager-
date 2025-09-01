from flask import Blueprint, request, jsonify
from bson import ObjectId
from app import mongo
from app.models.models import task_to_json
from app.validators.task_schema import TaskSchema
from app.services.task_scheduler import schedule_task, send_due_date_notification, process_report


tasks_bp = Blueprint("tasks", __name__)
task_schema = TaskSchema()

@tasks_bp.route("", methods=["POST"])
def create_task():
    data = request.get_json()
    errors = task_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    data["status"] = data.get("status", "pending")
    data["created_at"] = data.get("created_at")
    result = mongo.db.tasks.insert_one(data)
    task = mongo.db.tasks.find_one({"_id": result.inserted_id})
    return jsonify(task_to_json(task)), 201

@tasks_bp.route("", methods=["GET"])
def get_tasks():
    tasks = mongo.db.tasks.find()
    return jsonify([task_to_json(task) for task in tasks])

@tasks_bp.route("/<id>", methods=["GET"])
def get_task(id):
    task = mongo.db.tasks.find_one({"_id": ObjectId(id)})
    if not task:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task_to_json(task))

@tasks_bp.route("/<id>", methods=["PUT"])
def update_task(id):
    data = request.get_json()
    errors = task_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    result = mongo.db.tasks.update_one({"_id": ObjectId(id)}, {"$set": data})
    if result.matched_count == 0:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task updated"})

@tasks_bp.route("/<id>", methods=["PATCH"])
def patch_task(id):
    data = request.get_json()
    result = mongo.db.tasks.update_one({"_id": ObjectId(id)}, {"$set": data})
    if result.matched_count == 0:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task partially updated"})

@tasks_bp.route("/<id>", methods=["DELETE"])
def delete_task(id):
    result = mongo.db.tasks.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task deleted"})

@tasks_bp.route("/status/<status>", methods=["GET"])
def get_tasks_by_status(status):
    tasks = mongo.db.tasks.find({"status": status})
    return jsonify([task_to_json(task) for task in tasks])

@tasks_bp.route("/<id>/scheduled", methods=["POST"])
def schedule_task_endpoint_int(id):
    data = request.json
    delay_seconds = data.get("delay", 10)
    task_id = ObjectId(id)

    send_due_date_notification.apply_async(args=[str(task_id)], countdown=delay_seconds)

    return jsonify({"message": f"Task scheduled for ID {id} in {delay_seconds} seconds"}), 200


@tasks_bp.route("/schedule-report", methods=["POST"])
def schedule_report():
    process_report.delay()##broker
    return jsonify({"message": "Reporte programado en segundo plano"}), 200


