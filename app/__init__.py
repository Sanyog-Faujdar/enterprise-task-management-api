
from flask import Flask
from flasgger import Swagger

from app.routes.auth_routes import auth_bp
from app.routes.task_routes import task_bp
from app.config import Config
from app.extensions import db, migrate, jwt


def create_app(test_config=None):
    app = Flask(__name__)

    # Load default configuration
    app.config.from_object(Config)

    # Override configuration when running tests
    if test_config:
        app.config.update(test_config)

    # Initialize extensions
    db.init_app(app)

    # Import models so SQLAlchemy registers them
    from app.models.user_models import User
    from app.models.task_models import Task
    from app.models.task_assignment_model import TaskAssignment
    from app.models.activity_log_model import ActivityLog

    migrate.init_app(app, db)
    jwt.init_app(app)

    swagger_template = {
        "swagger": "2.0",
        "info": {
            "title": "Enterprise Task Management API",
            "description": (
                "REST API built with Flask, PostgreSQL and JWT "
                "Authentication featuring RBAC, Activity Logs, "
                "Dashboard analytics and Task Workflow."
            ),
            "version": "1.0.0",
            "contact": {
                "name": "Sanyog Faujdar"
            }
        },
        "securityDefinitions": {
            "Bearer": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header",
                "description": (
                    "Enter JWT token in this format:\n\n"
                    "Bearer <your_access_token>"
                )
            }
        }
    }

    Swagger(app, template=swagger_template)

    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    @app.route("/")
    def home():
        return {
            "status": "running",
            "project": "Enterprise Task Management API",
            "docs": "/apidocs/"
        }, 200

    return app
