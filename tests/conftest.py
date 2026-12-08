
import pytest
from datetime import date

from app import create_app
from app.extensions import db
from app.models.user_models import User
from app.models.task_models import Task
from flask_jwt_extended import create_access_token


@pytest.fixture()
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "SECRET_KEY": "enterprise-test-secret-key-2026",
        "JWT_SECRET_KEY": "enterprise-test-jwt-secret-key-2026-secure",
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def user_factory(app):
    def create_user(
        name="Test User",
        email="test@example.com",
        role=User.ROLE_MEMBER
    ):
        user = User(
            name=name,
            email=email,
            password="test-password-hash",
            role=role
        )
        db.session.add(user)
        db.session.commit()
        return user

    return create_user


@pytest.fixture()
def auth_headers(app):
    def get_headers(user):
        with app.app_context():
            token = create_access_token(
                identity=str(user.user_id)
            )

        return {
            "Authorization": f"Bearer {token}"
        }

    return get_headers


@pytest.fixture()
def task_factory():
    def create_task(created_by, title="Test Task", project_head_id=None):
        task = Task(
            created_by=created_by.user_id,
            title=title,
            description="Test task description",
            status=Task.STATUS_CREATED,
            deadline=date(2027, 1, 15),
            project_head_id=project_head_id
        )

        db.session.add(task)
        db.session.commit()

        return task

    return create_task
