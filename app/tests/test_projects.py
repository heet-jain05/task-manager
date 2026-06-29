from app.tests.conftest import client

def get_token():
    response = client.post(
        "/auth/token", data={"username": "test@example.com", "password": "123456"}
    )

    return response.json()["access_token"]

def test_create_project():
    token = get_token()

    response = client.post(
        "/projects",
        json={"name": "Test Project", "description": "Testing"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Test Project"
