from app.tests.conftest import client

def test_register_user():
    response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "123456",
            "full_name": "Test User",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == "test@example.com"

def test_login_user():
    response = client.post(
        "/auth/token", data={"username": "test@example.com", "password": "123456"}
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
