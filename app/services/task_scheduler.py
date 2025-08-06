from celery import Celery
from app import mongo
from bson import ObjectId
import os

celery = Celery(
    "tasks",
    broker=os.getenv("RABBITMQ_URL"),
    backend="rpc://"
)

@celery.task
def schedule_task(task_id):
    task = mongo.db.tasks.find_one({"_id": ObjectId(task_id)})
    if task:
        print(f"Processing async task for: {task['title']}")
