from flask import Flask
from flask_pymongo import PyMongo
from .config import Config
from dotenv import load_dotenv 

load_dotenv()
mongo = PyMongo()

def create_app(config_class='app.config.Config'):
    app = Flask(__name__)

    if config_class:
        app.config.from_object(config_class)
    else:
        from .config import Config
        app.config.from_object(Config)

    mongo.init_app(app)

    from app.routes.tasks_routes import tasks_bp
    app.register_blueprint(tasks_bp, url_prefix="/tasks")

    return app
