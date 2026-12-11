# Chat Bot Support Backend

Бэкенд для чат-бота поддержки интернет провайдера.


## Стек технологий

- **Язык:** Python 3.14
- **Фреймворк:** FastAPI
- **База данных:** SQLite + SQLAlchemy 2.0 (async)
- **Миграции:** Alembic
- **Аутентификация:** JWT + Argon2
- **Валидация:** Pydantic v2


## Установка

1. Клонируйте репозиторий:

```bash
git clone https://github.com/kVOnz/chat_bot_project_backend.git
```

2. Создайте виртуальное окружение и установите зависимости

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. Создайте файл .env в корне проекта

```
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite+aiosqlite:///./chatbot.db
```

4. Примените миграции БД

```bash
alembic upgrade head
```

5. Запуск

```bash
uvicorn app.main:app --reload
```