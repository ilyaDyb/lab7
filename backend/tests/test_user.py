"""Регрессионные тесты REST API пользователей."""

from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.session import engine
from user_backend.models.base import Base
from user_backend.models.user import User  # noqa: F401 — регистрация модели в metadata


@pytest.fixture(scope="session", autouse=True)
def prepare_database():
    """Создаёт таблицы перед тестами и удаляет их после завершения набора."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def create_user(client: TestClient) -> tuple[int, dict]:
    suffix = uuid4().hex[:10]
    payload = {"name": f"Test User {suffix}", "age": 20, "male": True}
    response = client.post("/api/v1/users/", json=payload)
    assert response.status_code == 201, response.text
    user_id = response.json()
    assert isinstance(user_id, int)
    return user_id, payload


def test_create_user_and_get_by_id(client: TestClient):
    """Создание пользователя и получение его по идентификатору."""
    user_id, payload = create_user(client)

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json() == {"id": user_id, **payload}


def test_get_nonexistent_user_returns_404(client: TestClient):
    """Для отсутствующего пользователя API возвращает 404."""
    response = client.get("/api/v1/users/2147483000")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_users_returns_list(client: TestClient):
    """Получение списка пользователей возвращает массив."""
    user_id, payload = create_user(client)

    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert {"id": user_id, **payload} in response.json()


def test_update_user(client: TestClient):
    """Изменение полей пользователя."""
    user_id, payload = create_user(client)
    updated_name = f"Updated {uuid4().hex[:8]}"

    response = client.put(
        f"/api/v1/users/{user_id}",
        json={"name": updated_name, "age": 21, "male": False},
    )

    assert response.status_code == 204
    get_response = client.get(f"/api/v1/users/{user_id}")
    assert get_response.status_code == 200
    assert get_response.json() == {
        "id": user_id,
        "name": updated_name,
        "age": 21,
        "male": False,
    }


def test_delete_user(client: TestClient):
    """Удаление пользователя и проверка его отсутствия."""
    user_id, _ = create_user(client)

    response = client.delete("/api/v1/users", params={"user_id": user_id})

    assert response.status_code == 204
    assert response.content == b""
    get_response = client.get(f"/api/v1/users/{user_id}")
    assert get_response.status_code == 404
