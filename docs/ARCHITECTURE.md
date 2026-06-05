# Architecture

GlycoGuard AI uses a decoupled service model. The critical ingestion path is kept separate from the conversational AI path so slow or expensive AI calls cannot delay emergency alert checks.

## System Diagram

```mermaid
flowchart TB
    patient["Patient Mobile App<br/>Flutter / React Native"] --> gateway["API Gateway / Reverse Proxy<br/>Nginx"]
    doctor["Doctor Web Dashboard<br/>Next.js / React"] --> gateway

    gateway --> core["Core Application Services<br/>FastAPI / Python"]
    gateway --> ai["AI Chat and Analytics<br/>LangChain / OpenAI"]

    core <--> ai
    core --> postgres[("PostgreSQL<br/>users, vitals, alerts, audit")]
    ai --> redis[("Redis<br/>chat context and throttling")]
    core --> broker["RabbitMQ"]
    broker --> worker["Celery Worker"]
    worker --> notify["SMS / Push Notification Providers"]
```

## Main Components

- `app/main.py`: FastAPI application entrypoint and health check.
- `app/api/v1/auth.py`: registration, token login, and current-user endpoint.
- `app/api/v1/vitals.py`: patient vital record ingestion.
- `app/api/v1/chat.py`: lifestyle chat endpoint.
- `app/services/thresholds.py`: critical vital threshold rules.
- `app/services/chat_guardrails.py`: emergency phrase detection.
- `app/services/chat_service.py`: Redis context and LLM call boundary.
- `app/worker/tasks.py`: Celery task for alert checks.
- `infra/nginx/nginx.conf`: reverse proxy configuration.

## Critical Ingestion Flow

1. Patient submits vitals to `POST /api/v1/vitals`.
2. FastAPI validates the payload with Pydantic.
3. The vital record is persisted.
4. An audit log is written.
5. A background task enqueues alert evaluation through Celery.
6. If thresholds are critical, notification payloads are sent to configured SMS/push webhooks.

The patient response should not wait for external notification provider latency.

## Conversational Chat Flow

1. Patient submits a message to `POST /api/v1/chat`.
2. The service checks emergency phrase patterns first.
3. Emergency messages return a fixed safety response and skip the LLM.
4. Non-emergency messages load recent context from Redis.
5. The prompt is sent to the LLM only if an API key is configured.
6. The chat turn is stored back into Redis with a rolling history window.

## Storage

- PostgreSQL is the production primary database.
- Redis is used for short-lived chat context and can also support throttling.
- RabbitMQ carries async alert tasks.
- SQLite is supported only for local demo runs.

## Runtime Modes

- `local`: creates database tables automatically at startup for development.
- `demo`: starts the API route surface without database bootstrap.
- production-like Docker mode: uses PostgreSQL, Redis, RabbitMQ, and Nginx.
