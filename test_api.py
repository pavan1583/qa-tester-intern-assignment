import requests

BASE_URL = "https://reqres.in"


def test_get_users_success_and_body_shape():
    response = requests.get(
        f"{BASE_URL}/api/users",
        params={"page": 2},
        timeout=20,
    )

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, dict)
    assert isinstance(body.get("page"), int)
    assert isinstance(body.get("data"), list)
    assert len(body["data"]) > 0

    user = body["data"][0]
    assert {"id", "email", "first_name", "last_name", "avatar"} <= user.keys()


def test_post_create_user_success_and_body_shape():
    payload = {"name": "Pawan Patil", "job": "QA Tester"}
    response = requests.post(
        f"{BASE_URL}/api/users",
        json=payload,
        timeout=20,
    )

    assert response.status_code == 201
    body = response.json()
    assert body.get("name") == payload["name"]
    assert body.get("job") == payload["job"]
    assert isinstance(body.get("id"), str)
    assert isinstance(body.get("createdAt"), str)


def test_login_with_missing_password_returns_validation_error():
    payload = {"email": "peter@klaven"}
    response = requests.post(
        f"{BASE_URL}/api/login",
        json=payload,
        timeout=20,
    )

    assert response.status_code == 400
    body = response.json()
    assert isinstance(body, dict)
    assert body.get("error") == "Missing password"


def test_get_nonexistent_user_returns_404_and_empty_object():
    response = requests.get(f"{BASE_URL}/api/users/23", timeout=20)

    assert response.status_code == 404
    assert response.json() == {}
