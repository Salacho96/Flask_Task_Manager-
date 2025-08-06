import os

class Config:
    MONGO_URI = "mongodb://mongo:27017/flask_tasks"
    CELERY_BROKER_URL = "amqp://guest:guest@rabbitmq:5672/"
    CELERY_RESULT_BACKEND = "rpc://"
