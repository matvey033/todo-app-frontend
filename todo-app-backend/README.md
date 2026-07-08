# Todo App Backend

## Запуск

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
docker run --name todo-postgres -e POSTGRES_PASSWORD=admin -p 5432:5432 -d postgres
docker run -d --name todo-redis -p 6380:6379 redis:7
uvicorn app.app:app --reload --port 8080
```

API будет доступно на `http://127.0.0.1:8080`.
