
def register_user(client, name="Sanyog", email="sanyog@test.com",
                  password="password123"):
    return client.post("/register", json={
        "name": name,
        "email": email,
        "password": password
    })


def login_user(client, credential="sanyog@test.com",
               password="password123"):
    return client.post("/login", json={
        "login_credential": credential,
        "password": password
    })


def test_register_success(client):
    response = register_user(client)

    assert response.status_code == 201
    assert response.json["email"] == "sanyog@test.com"
    assert response.json["role"] == "member"


def test_register_missing_name(client):
    response = client.post("/register", json={
        "email": "test@test.com",
        "password": "password123"
    })

    assert response.status_code == 400


def test_register_invalid_email(client):
    response = client.post("/register", json={
        "name": "Sanyog",
        "email": "invalid-email",
        "password": "password123"
    })

    assert response.status_code == 400


def test_register_short_password(client):
    response = register_user(client, password="123")

    assert response.status_code == 400


def test_register_duplicate_email(client):
    register_user(client)

    response = register_user(client)

    assert response.status_code == 409


def test_login_with_email(client):
    register_user(client)

    response = login_user(client)

    assert response.status_code == 200
    assert "access_token" in response.json


def test_login_with_name(client):
    register_user(client)

    response = login_user(client, credential="Sanyog")

    assert response.status_code == 200
    assert "access_token" in response.json


def test_login_wrong_password(client):
    register_user(client)

    response = login_user(client, password="wrongpassword")

    assert response.status_code == 401


def test_login_unknown_user(client):
    response = login_user(client)

    assert response.status_code == 401


def test_profile_without_token(client):
    response = client.get("/profile")

    assert response.status_code == 401


def test_profile_with_token(client):
    register_user(client)

    login_response = login_user(client)

    token = login_response.json["access_token"]

    response = client.get(
        "/profile",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json["email"] == "sanyog@test.com"
