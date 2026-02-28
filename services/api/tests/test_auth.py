def test_signup_login_me_logout_flow(client):
    signup = client.post(
        "/auth/signup",
        json={"email": "user@example.com", "password": "StrongPass123!"},
    )
    assert signup.status_code == 201
    signup_body = signup.json()
    assert signup_body["token_type"] == "bearer"
    assert signup_body["user"]["email"] == "user@example.com"

    access_token = signup_body["access_token"]
    auth_header = {"Authorization": f"Bearer {access_token}"}

    me = client.get("/auth/me", headers=auth_header)
    assert me.status_code == 200
    assert me.json()["user"]["email"] == "user@example.com"

    logout = client.post("/auth/logout", headers=auth_header)
    assert logout.status_code == 200
    assert logout.json()["status"] == "logged_out"

    me_after_logout = client.get("/auth/me", headers=auth_header)
    assert me_after_logout.status_code == 401
    assert me_after_logout.json()["error"]["code"] == "AUTH_INVALID_TOKEN"


def test_login_rejects_invalid_credentials(client):
    client.post(
        "/auth/signup",
        json={"email": "user2@example.com", "password": "StrongPass123!"},
    )

    login = client.post(
        "/auth/login",
        json={"email": "user2@example.com", "password": "WrongPassword123!"},
    )
    assert login.status_code == 401
    assert login.json()["error"]["code"] == "AUTH_INVALID_CREDENTIALS"

