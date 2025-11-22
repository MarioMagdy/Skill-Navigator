import logging
from flask import Flask
from flask_cors import CORS
from .config import get_config
from .db.session import init_db, db
from .routes import register_blueprints
from .utils.error_handlers import register_error_handlers


def create_app(config_name=None):
    app = Flask(__name__)
    config = get_config(config_name)
    app.config.from_object(config)

    logging.basicConfig(level=config.LOG_LEVEL, format='%(asctime)s [%(levelname)s] %(name)s: %(message)s')

    CORS(app, origins=config.CORS_ORIGINS, supports_credentials=True)

    init_db(app)
    register_blueprints(app)
    register_error_handlers(app)
    return app


__all__ = ["create_app", "db"]
