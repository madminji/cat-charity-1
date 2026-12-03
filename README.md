# cat-charity-1

# QRKot

Сервис для благотворительного фонда поддержки котиков. Фонд собирает
пожертвования на целевые проекты. Деньги распределяются автоматически:
сначала закрываются проекты, созданные раньше.


## Технологии

- Python 3.12
- FastAPI
- SQLAlchemy 2.0 (async) + aiosqlite
- Alembic
- Pydantic v2
- SQLite

## Как запустить проект

1. Клонируйте репозиторий и перейдите в папку проекта:

```
git clone git@github.com:madminji/cat-charity-1.git
cd cat-charity-1
```

2. Создайте и активируйте виртуальное окружение:

```
python -m venv .venv
source .venv/Scripts/activate   # Windows
# source .venv/bin/activate     # Linux / macOS
```

3. Установите зависимости:

```
pip install -r requirements.txt
```

4. Создайте файл `.env` в корне проекта:

```
APP_TITLE=Благотворительный фонд поддержки котиков QRKot
DATABASE_URL=sqlite+aiosqlite:///./fastapi.db
```

5. Примените миграции:

```
alembic upgrade head
```

6. Запустите сервер:

```
uvicorn app.main:app --reload
```

Документация API (Swagger): http://127.0.0.1:8000/docs

## Основные эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/charity_project/` | Список всех проектов |
| POST | `/charity_project/` | Создать проект |
| PATCH | `/charity_project/{id}` | Редактировать проект |
| DELETE | `/charity_project/{id}` | Удалить проект |
| GET | `/donation/` | Список всех пожертвований |
| POST | `/donation/` | Создать пожертвование |


## Автор

[Мадина Тахирова](https://github.com/madminji)