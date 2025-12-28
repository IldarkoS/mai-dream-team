# Микросервис Task CRUD (FastAPI)

Минимальный контекст, чтобы быстро интегрировать сервис как микросервис.

Быстрый старт (Docker):
```
docker compose up --build
```

Быстрый старт (локально):
```
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Сервис:
- Базовый URL: http://localhost:8000
- Проверка: GET /docs (OpenAPI UI)

API:
- POST /v1/tasks
- GET /v1/tasks/{id}
- PUT /v1/tasks/{id}
- DELETE /v1/tasks/{id}

DTO:
- TaskIn: title, description?, status?, due_date?
- TaskOut: id, title, description, status, due_date, created_at, updated_at

Примеры (curl):
```
curl -s -X POST http://localhost:8000/v1/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Task 1\",\"description\":\"demo\",\"status\":\"todo\"}"

curl -s http://localhost:8000/v1/tasks/1

curl -s -X PUT http://localhost:8000/v1/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Task 1 updated\",\"status\":\"in_progress\"}"

curl -i -X DELETE http://localhost:8000/v1/tasks/1
```

Подсказка для интеграции через Gateway (Go):
- Вызывай `POST /v1/tasks` или `PUT/GET/DELETE` по входящему запросу.
- Используй `Content-Type: application/json`.
- Тело ответа отдавай как есть; коды ответа: 201/200/204.
