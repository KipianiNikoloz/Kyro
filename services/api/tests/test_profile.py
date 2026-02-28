def _signup_and_get_token(client) -> str:
    response = client.post(
        "/auth/signup",
        json={"email": "profile@example.com", "password": "StrongPass123!"},
    )
    assert response.status_code == 201
    return response.json()["access_token"]


def test_profile_get_put_flow(client):
    token = _signup_and_get_token(client)
    auth_header = {"Authorization": f"Bearer {token}"}

    missing = client.get("/profile", headers=auth_header)
    assert missing.status_code == 404
    assert missing.json()["error"]["code"] == "PROFILE_NOT_FOUND"

    upsert = client.put(
        "/profile",
        headers=auth_header,
        json={
            "height_cm": 180,
            "weight_kg": 82.5,
            "age": 32,
            "activity_level": "moderate",
            "goals_json": {"fat_loss": True},
            "constraints_json": {"allergies": ["peanuts"]},
            "preferences_json": {"diet_style": "mediterranean"},
        },
    )
    assert upsert.status_code == 200
    upsert_body = upsert.json()
    assert upsert_body["height_cm"] == 180
    assert upsert_body["goals_json"] == {"fat_loss": True}

    fetched = client.get("/profile", headers=auth_header)
    assert fetched.status_code == 200
    fetched_body = fetched.json()
    assert fetched_body["weight_kg"] == 82.5
    assert fetched_body["constraints_json"] == {"allergies": ["peanuts"]}


def test_profile_requires_authentication(client):
    response = client.get("/profile")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTH_MISSING_TOKEN"

