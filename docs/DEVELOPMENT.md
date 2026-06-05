# Development Guide

## Repository Layout

```text
app/
  api/              HTTP route handlers and dependencies
  core/             config and security helpers
  db/               database engine/session/bootstrap
  models/           SQLAlchemy models
  schemas/          Pydantic request/response models
  services/         business logic and external service boundaries
  worker/           Celery application and tasks
infra/
  nginx/            reverse proxy config
tests/              focused safety and service tests
```

## Docker Run

Use Docker when available:

```bash
copy .env.example .env
docker compose up --build
```

Open:

```text
http://localhost:8080/docs
```

## Local API Demo Run

This path is useful when Docker is not installed.

```bash
python -m pip install --target .deps -r requirements-local.txt
set PYTHONPATH=.deps
set DATABASE_URL=sqlite+aiosqlite:///:memory:
set ENVIRONMENT=demo
python -m uvicorn app.main:app --host 127.0.0.1 --port 8010
```

Open:

```text
http://127.0.0.1:8010/docs
```

Demo mode loads the route surface but skips database bootstrap. Use Docker/PostgreSQL for full database-backed workflows.

## Tests

```bash
python -m pytest tests
```

Current tests cover:

- Critical vital thresholds.
- Non-critical vital readings.
- Emergency chat phrase detection.
- Non-emergency lifestyle chat phrase handling.

## Environment Variables

Important variables:

- `SECRET_KEY`: JWT signing key.
- `DATABASE_URL`: SQLAlchemy async database URL.
- `REDIS_URL`: Redis URL for chat context.
- `CELERY_BROKER_URL`: RabbitMQ broker URL.
- `CELERY_RESULT_BACKEND`: Celery result backend.
- `OPENAI_API_KEY`: optional LLM API key.
- `ALERT_SMS_WEBHOOK_URL`: optional SMS provider webhook.
- `ALERT_PUSH_WEBHOOK_URL`: optional push provider webhook.

## Git Hygiene

Ignored local artifacts include:

- `.deps/`
- `.venv/`
- `.run-venv/`
- `.tmp/`
- local database files
- logs
- Python caches

Do not commit `.env`, local databases, provider credentials, or generated dependency folders.
