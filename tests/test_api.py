import pytest
from fastapi.testclient import TestClient
from app.bot.logic import get_bot_response


# Тесты авторизации, регистрация
class TestRegister:
    def test_register_success(self, client: TestClient):
        """Успешная регистрация нового пользователя"""
        response = client.post("/auth/register", json={
            "email": "new_user_001@example.com",
            "password": "strongpassword123"
        })
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert data["email"] == "new_user_001@example.com"
        assert "password" not in data  # пароль не должен возвращаться

    def test_register_duplicate_email(self, client: TestClient):
        """Повторная регистрация с тем же email"""
        email = "duplicate_001@example.com"
        client.post("/auth/register", json={
            "email": email,
            "password": "password123"
        })
        response = client.post("/auth/register", json={
            "email": email,
            "password": "anotherpassword123"
        })
        assert response.status_code == 400

    def test_register_invalid_email(self, client: TestClient):
        """Регистрация с невалидным email"""
        response = client.post("/auth/register", json={
            "email": "не-email",
            "password": "password123"
        })
        assert response.status_code == 422

    def test_register_short_password(self, client: TestClient):
        """Регистрация со слишком коротким паролем"""
        response = client.post("/auth/register", json={
            "email": "short_pass@example.com",
            "password": "123"
        })
        assert response.status_code == 422


# Тесты авторизации, логин
class TestLogin:
# успешный вход в систему
    def test_login_success(self, client: TestClient):
        email = "login_success_001@example.com"
        client.post("/auth/register", json={
            "email": email,
            "password": "password123"
        })
        response = client.post("/auth/login", json={
            "email": email,
            "password": "password123"
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

# вход с неверным паролем
    def test_login_wrong_password(self, client: TestClient):
        email = "wrong_pass_001@example.com"
        client.post("/auth/register", json={
            "email": email,
            "password": "correct_password"
        })
        response = client.post("/auth/login", json={
            "email": email,
            "password": "wrong_password"
        })
        assert response.status_code == 401

# вход несуществующего пользователя
    def test_login_nonexistent_user(self, client: TestClient):
        response = client.post("/auth/login", json={
            "email": "nobody@example.com",
            "password": "password123"
        })
        assert response.status_code == 401


# Тесты для чата
class TestChat:
# создание сессии чата с валидным токеном
    def test_create_session(self, client: TestClient, auth_token: str):
        response = client.post(
            "/chat/session",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert "user_id" in data

# создание сессии без токена
    def test_create_session_no_auth(self, client: TestClient):
        response = client.post("/chat/session")
        assert response.status_code == 401

# отправка сообщения в сессию
    def test_send_message(self, client: TestClient, auth_token: str, session_id: str):
        response = client.post(
            "/chat/message",
            headers={"Authorization": f"Bearer {auth_token}"},
            json={"text": "привет", "session_id": session_id}
        )
        assert response.status_code == 200
        data = response.json()
        assert "text" in data
        assert data["role"] == "bot"

# получение истории сообщений
    def test_get_history(self, client: TestClient, auth_token: str, session_id: str):
        response = client.get(
            f"/chat/history/{session_id}",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        assert response.status_code == 200
        messages = response.json()
        assert isinstance(messages, list)
        assert len(messages) >= 2


# Логика бота
class TestBot:
# бот отвечает на приветствие
    def test_bot_greeting(self):
        response = get_bot_response("привет")
        assert isinstance(response, str)
        assert len(response) > 0

# бот отвечает на вопрос о тарифах
    def test_bot_tariff(self):
        response = get_bot_response("сколько стоит тариф?")
        assert isinstance(response, str)
        assert len(response) > 0

# бот отвечает на вопрос о проблеме
    def test_bot_problem(self):
        response = get_bot_response("у меня не работает интернет")
        assert isinstance(response, str)
        assert len(response) > 0

# бот отвечает по умолчанию на неизвестный вопрос
    def test_bot_default(self):
        response = get_bot_response("квантовая физика и чёрные дыры")
        assert isinstance(response, str)
        assert len(response) > 0

# бот понимает текст в любом регистре
    def test_bot_case_insensitive(self):
        response_lower = get_bot_response("привет")
        response_upper = get_bot_response("ПРИВЕТ")
        assert response_lower == response_upper

# Тесты для .env файла
class TestConfig:
# проверка загрузки переменных окружения
    def test_env_variables_loaded(self):
        import os
        from dotenv import load_dotenv
        load_dotenv()

        required_vars = [
            "SECRET_KEY",
            "ALGORITHM",
            "ACCESS_TOKEN_EXPIRE_MINUTES",
        ]

        for var in required_vars:
            value = os.getenv(var)
            assert value is not None, f"Переменная {var} не найдена в .env"
            assert len(value) > 0, f"Переменная {var} пустая"