# Chat Bot Support Backend

Бэкенд для чат-бота технической поддержки интернет-провайдера. Реализует REST API для обработки сообщений, авторизации пользователей и хранения истории переписки в базе данных.


## Стек технологий

- **Язык:** Python 3.14
- **Фреймворк:** FastAPI
- **База данных:** SQLite + SQLAlchemy 2.0 (async)
- **Миграции:** Alembic
- **Аутентификация:** JWT + Argon2
- **Валидация:** Pydantic v2


## Структура проекта
```
📁 chat_bot_project_backend/
├── 📄 README.md ← Документация
├── 📄 requirements.txt ← Зависимости Python
├── 📄 .env ← Переменные окружения
├── 📄 alembic.ini ← Конфигурация Alembic
├── 📁 alembic/ ← Миграции базы данных
│ └── 📁 versions/ ← Файлы миграций
├── 📁 app/ ← Основной код приложения
│ ├── 📄 init.py ← Делает app пакетом
│ ├── 📄 main.py ← Точка входа FastAPI, CORS, подключение роутеров
│ ├── 📁 api/ ← HTTP-эндпоинты
│ │ ├── 📄 init.py
│ │ ├── 📄 deps.py ← Зависимости (get_current_user для JWT)
│ │ └── 📁 routers/ ← Маршруты
│ │ ├── 📄 init.py
│ │ ├── 📄 auth.py ← Регистрация и логин (/auth/register, /auth/login)
│ │ └── 📄 chat.py ← Чат и сообщения (/chat/session, /chat/message, /chat/history)
│ ├── 📁 bot/ ← Логика бота
│ │ ├── 📄 init.py
│ │ └── 📄 logic.py ← Функция get_bot_response() с ключевыми словами
│ ├── 📁 core/ ← Ядро приложения
│ │ ├── 📄 init.py
│ │ ├── 📄 config.py ← Настройки из .env через pydantic-settings
│ │ ├── 📄 database.py ← Подключение к БД (engine, AsyncSessionLocal)
│ │ └── 📄 security.py ← JWT (create/decode token) и Argon2 (hash/verify password)
│ ├── 📁 models/ ← SQLAlchemy модели (таблицы БД)
│ │ ├── 📄 init.py ← Базовый класс Base
│ │ ├── 📄 user.py ← Таблица users (id, email, password_hash)
│ │ ├── 📄 session.py ← Таблица sessions (id, user_id, created_at)
│ │ └── 📄 message.py ← Таблица messages (id, session_id, sender, text)
│ ├── 📁 repositories/ ← CRUD-операции с БД (паттерн Repository)
│ │ ├── 📄 init.py
│ │ ├── 📄 users.py ← create_user, get_user_by_email, authenticate
│ │ ├── 📄 sessions.py ← create_session, get_session_by_id
│ │ └── 📄 messages.py ← create_message, get_messages_by_session
│ └── 📁 schemas/ ← Pydantic схемы (валидация запросов/ответов)
│ ├── 📄 init.py
│ ├── 📄 user.py ← UserCreate, UserOut
│ ├── 📄 session.py ← SessionCreate, SessionOut
│ └── 📄 message.py ← MessageCreate, MessageOut
└── 📁 tests/ ← Тесты (pytest)
├── 📄 conftest.py ← Фикстуры (тестовая БД, клиент, пользователь)
├── 📄 test_bot_logic.py ← Юнит-тесты для логики бота
├── 📄 test_auth.py ← Интеграционные тесты для авторизации
└── 📄 test_chat.py ← Интеграционные тесты для чата
```

## Архитектура

Проект следует принципу разделения ответственности:
- **routers/** — принимают HTTP-запросы, вызывают зависимости
- **repositories/** — инкапсулируют работу с БД (CRUD)
- **services/** (bot/logic.py) — бизнес-логика
- **models/** — структура базы данных
- **schemas/** — валидация входных/выходных данных

## API Endpoints

### Публичные (без авторизации)
- `POST /auth/register` — регистрация нового пользователя
- `POST /auth/login` — вход, возвращает JWT-токен
- `POST /chat/message/demo` — демо-эндпоинт для тестирования логики бота (без БД)

### Защищённые (требуют JWT-токен в заголовке `Authorization: Bearer`)
- `POST /chat/session` — создать новую сессию чата
- `POST /chat/message` — отправить сообщение (требует `session_id` в query-параметрах)
- `GET /chat/history/{session_id}` — получить историю сообщений сессии

### Коды ответов
- `200 OK` — успешный запрос
- `400 Bad Request` — email уже зарегистрирован
- `401 Unauthorized` — неверный пароль/токен
- `403 Forbidden` — доступ к чужой сессии
- `404 Not Found` — сессия не найдена
- `422 Unprocessable Entity` — невалидные данные (автоматически от Pydantic)


## Установка и запуск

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