from flask import Flask
from flask_pymongo import PyMongo
from .config import Config
from dotenv import load_dotenv 

load_dotenv()
mongo = PyMongo()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mongo.init_app(app)

    from app.routes.tasks_routes import tasks_bp
    app.register_blueprint(tasks_bp, url_prefix="/tasks")

    return app
