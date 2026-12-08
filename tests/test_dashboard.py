
from app.models.task_assignment_model import TaskAssignment
from app.models.task_models import Task


def test_admin_dashboard(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    task_factory(admin)

    response = client.get(
        "/dashboard",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert "users" in response.json
    assert "tasks" in response.json
    assert "activity" in response.json

    assert response.json["users"]["admins"] == 1
    assert response.json["tasks"]["total"] == 1


def test_project_head_dashboard(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    head = user_factory(
        name="Head",
        email="head@test.com",
        role="project_head"
    )

    task_factory(
        admin,
        project_head_id=head.user_id
    )

    response = client.get(
        "/dashboard",
        headers=auth_headers(head)
    )

    assert response.status_code == 200
    assert "users" in response.json
    assert "tasks" in response.json
    assert response.json["tasks"]["total_tasks"] == 1


def test_member_dashboard(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    member = user_factory(
        name="Member",
        email="member@test.com"
    )

    task = task_factory(admin)

    from app.extensions import db

    assignment = TaskAssignment(
        task_id=task.task_id,
        member_id=member.user_id
    )

    db.session.add(assignment)
    db.session.commit()

    response = client.get(
        "/dashboard",
        headers=auth_headers(member)
    )

    assert response.status_code == 200
    assert "tasks" in response.json
    assert response.json["tasks"]["total"] == 1


def test_dashboard_requires_authentication(client):
    response = client.get("/dashboard")

    assert response.status_code == 401
