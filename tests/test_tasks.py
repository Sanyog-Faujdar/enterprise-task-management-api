
def test_admin_can_create_task(client, user_factory, auth_headers):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    response = client.post(
        "/tasks",
        json={
            "title": "Build API",
            "description": "Create REST API",
            "deadline": "2027-01-15"
        },
        headers=auth_headers(admin)
    )

    assert response.status_code == 201
    assert response.json["title"] == "Build API"


def test_member_cannot_create_task(client, user_factory, auth_headers):
    member = user_factory()

    response = client.post(
        "/tasks",
        json={
            "title": "Unauthorized Task",
            "deadline": "2027-01-15"
        },
        headers=auth_headers(member)
    )

    assert response.status_code == 403


def test_create_task_without_data(client, user_factory, auth_headers):
    admin = user_factory(role="admin")

    response = client.post(
        "/tasks",
        headers=auth_headers(admin)
    )

    assert response.status_code == 415 or response.status_code == 400


def test_unauthenticated_user_cannot_get_tasks(client):
    response = client.get("/tasks")

    assert response.status_code == 401


def test_admin_can_get_tasks(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(role="admin")
    task_factory(admin)

    response = client.get(
        "/tasks",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert len(response.json) == 1


def test_admin_can_get_single_task(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(role="admin")
    task = task_factory(admin)

    response = client.get(
        f"/tasks/{task.task_id}",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert response.json["title"] == "Test Task"


def test_get_nonexistent_task(client, user_factory, auth_headers):
    admin = user_factory(role="admin")

    response = client.get(
        "/tasks/9999",
        headers=auth_headers(admin)
    )

    assert response.status_code == 404


def test_member_cannot_access_unassigned_task(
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

    response = client.get(
        f"/tasks/{task.task_id}",
        headers=auth_headers(member)
    )

    assert response.status_code == 403


def test_admin_can_update_task(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(role="admin")
    task = task_factory(admin)

    response = client.put(
        f"/tasks/{task.task_id}",
        json={
            "title": "Updated Task",
            "description": "Updated description"
        },
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert response.json["title"] == "Updated Task"


def test_admin_can_delete_task(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(role="admin")
    task = task_factory(admin)

    response = client.delete(
        f"/tasks/{task.task_id}",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert response.json["message"] == "task moved to recycle bin"


def test_admin_can_restore_task(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(role="admin")
    task = task_factory(admin)

    client.delete(
        f"/tasks/{task.task_id}",
        headers=auth_headers(admin)
    )

    response = client.patch(
        f"/tasks/{task.task_id}/restore",
        headers=auth_headers(admin)
    )

    assert response.status_code == 200
    assert response.json["message"] == "task restored from recycle bin"


def test_member_cannot_delete_task(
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

    response = client.delete(
        f"/tasks/{task.task_id}",
        headers=auth_headers(member)
    )

    assert response.status_code == 403
