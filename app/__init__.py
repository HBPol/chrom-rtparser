from flask import Flask
from app.config import config_by_name

def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    from app.routes import main as main_blueprint
    app.register_blueprint(main_blueprint)

    return app
