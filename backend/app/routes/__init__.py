from flask import Blueprint
from .session_routes import session_bp
from .survey import survey_bp
from .games import games_bp
from .analysis import analysis_bp
from .careers import careers_bp


def register_blueprints(app):
    app.register_blueprint(session_bp)
    app.register_blueprint(survey_bp)
    app.register_blueprint(games_bp)
    app.register_blueprint(analysis_bp)
    app.register_blueprint(careers_bp)
