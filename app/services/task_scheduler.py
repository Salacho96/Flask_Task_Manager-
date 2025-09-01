from celery import Celery, shared_task
from pymongo import MongoClient
from bson import ObjectId
import time
from datetime import datetime

celery = Celery(
    "tasks",
    broker="amqp://guest:guest@rabbitmq:5672//",
    backend="rpc://"
)

client = MongoClient("mongodb://mongo:27017/flask_tasks")
db = client.flask_tasks

@celery.task
def schedule_task(task_id):
    from app import create_app, mongo
    flask_app = create_app()

    with flask_app.app_context():
        task = mongo.db.tasks.find_one({"_id": task_id})
        if task:
            print(f"Processing async task for: {task['title']}")
        else:
            print(f"Task with id {task_id} not found")

@shared_task##reconocida por Celery como una tarea asíncrona
def send_due_date_notification(task_id):
    client = MongoClient("mongodb://mongo:27017/flask_tasks")
    db = client.flask_tasks
    print(f"[DEBUG] Buscando tarea con ID: {task_id}")
    print(f"[DEBUG] Colecciones disponibles: {db.list_collection_names()}")
    try:
        task = db.tasks.find_one({"_id": ObjectId(task_id)})
    except Exception as e:
        print(f"[ERROR] ID inválido: {e}")
        return
    if task:
        print(f"🔔 Notificación: La tarea '{task['title']}' está próxima a su due_date.")
    else:
        print(f"⚠️ No se encontró la tarea con ID {task_id}")
    
    
@celery.task
def process_report():
    """Simula un proceso largo en segundo plano"""
    print("[Celery] Procesando reporte largo...")
    time.sleep(10)
    print("[Celery] Reporte completado")