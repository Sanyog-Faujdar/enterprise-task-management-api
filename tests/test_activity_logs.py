
from app.models.activity_log_model import ActivityLog


def test_task_creation_generates_activity_log(
    client, user_factory, auth_headers
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    response = client.post(
        "/tasks",
        json={
            "title": "Testing Activity",
            "description": "Activity log test",
            "deadline": "2027-01-15"
        },
        headers=auth_headers(admin)
    )

    assert response.status_code == 201

    logs_response = client.get(
        "/logs",
        headers=auth_headers(admin)
    )

    assert logs_response.status_code == 200
    assert logs_response.json["total"] == 1
    assert logs_response.json["logs"][0]["action"] == ActivityLog.ACTION_CREATED


def test_admin_can_view_logs(
    client, user_factory, auth_headers
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    response = client.get(
        "/logs",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert "logs" in response.json


def test_logs_require_authentication(client):
    response = client.get("/logs")

    assert response.status_code == 401


def test_logs_pagination(
    client, user_factory, auth_headers
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    response = client.get(
        "/logs?page=1&per_page=5",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert response.json["page"] == 1
    assert response.json["per_page"] == 5


def test_member_can_only_view_assigned_task_logs(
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

    # Create an activity log for the task
    from app.extensions import db

    log = ActivityLog(
        task_id=task.task_id,
        user_id=admin.user_id,
        action="TEST_ACTION",
        details="Test log"
    )

    db.session.add(log)
    db.session.commit()

    response = client.get(
        "/logs",
        headers=auth_headers(member)
    )

    assert response.status_code == 200
    assert response.json["total"] == 0
