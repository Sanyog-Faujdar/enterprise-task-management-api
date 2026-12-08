
def test_admin_can_assign_project_head(
    client, user_factory, auth_headers, task_factory
):
    admin = user_factory(
        name="Admin",
        email="admin@test.com",
        role="admin"
    )

    head = user_factory(
        name="Project Head",
        email="head@test.com",
        role="member"
    )

    task = task_factory(admin)

    response = client.post(
        f"/tasks/{task.task_id}/assign-head",
        json={"project_head_id": head.user_id},
        headers=auth_headers(admin)
    )

    assert response.status_code == 201
    assert response.json["assigned_to"] == head.user_id


def test_non_admin_cannot_assign_project_head(
    client, user_factory, auth_headers, task_factory
):
    member = user_factory()
    task = task_factory(member)

    head = user_factory(
        name="Head",
        email="head@test.com"
    )

    response = client.post(
        f"/tasks/{task.task_id}/assign-head",
        json={"project_head_id": head.user_id},
        headers=auth_headers(member)
    )

    assert response.status_code == 403


def test_admin_can_assign_member(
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

    member = user_factory(
        name="Member",
        email="member@test.com"
    )

    task = task_factory(admin, project_head_id=head.user_id)

    response = client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": member.user_id},
        headers=auth_headers(admin)
    )

    assert response.status_code == 201
    assert response.json["assigned_to"] == member.user_id


def test_project_head_can_assign_member(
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

    member = user_factory(
        name="Member",
        email="member@test.com"
    )

    task = task_factory(admin, project_head_id=head.user_id)

    response = client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": member.user_id},
        headers=auth_headers(head)
    )

    assert response.status_code == 201


def test_duplicate_member_assignment(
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

    member = user_factory(
        name="Member",
        email="member@test.com"
    )

    task = task_factory(admin, project_head_id=head.user_id)

    client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": member.user_id},
        headers=auth_headers(admin)
    )

    response = client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": member.user_id},
        headers=auth_headers(admin)
    )

    assert response.status_code == 409


def test_cannot_assign_member_before_project_head(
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

    response = client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": member.user_id},
        headers=auth_headers(admin)
    )

    assert response.status_code == 400


def test_member_cannot_assign_another_member(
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

    member = user_factory(
        name="Member",
        email="member@test.com"
    )

    another_member = user_factory(
        name="Another Member",
        email="another@test.com"
    )

    task = task_factory(admin, project_head_id=head.user_id)

    response = client.post(
        f"/tasks/{task.task_id}/assign-member",
        json={"user_id": another_member.user_id},
        headers=auth_headers(member)
    )

    assert response.status_code == 403
