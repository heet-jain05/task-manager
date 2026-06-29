from app.tests.conftest import client

def get_token():
    response = client.post(
        "/auth/token",
        data={
            "username": "test@example.com",
            "password": "123456"
        }
    )

    return response.json()["access_token"]

def create_project(token):
    response = client.post(
        "/projects",
        json={
            "name": "Task Project",
            "description": "Testing tasks"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    return response.json()["id"]

def test_create_task():
    token = get_token()

    project_id = create_project(token)

    response = client.post(
        f"/projects/{project_id}/tasks",
        json={
            "title": "Test Task",
            "description": "Task testing",
            "priority": 5
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Test Task"


def test_filter_tasks():
    token = get_token()

    project_id = create_project(token)

    client.post(
        f"/projects/{project_id}/tasks",
        json={
            "title": "Todo Task",
            "priority": 3
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    response = client.get(
        f"/projects/{project_id}/tasks?status=todo",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

def test_unauthorized_access():
    response = client.get("/projects")

    assert response.status_code == 401