# GlycoGuard AI Backend

FastAPI scaffold for the GlycoGuard AI architecture: authenticated vitals ingestion, emergency threshold detection, audit logging, Redis-backed chat context, guardrailed AI chat, and asynchronous notification workers.

## Architecture

```mermaid
flowchart TB
    patient[Patient Mobile App] --> gateway[API Gateway / Reverse Proxy]
    doctor[Doctor Web Dashboard] --> gateway
    gateway --> api[Core Application Services<br/>FastAPI]
    gateway --> chat[AI Chat & Analytics<br/>LangChain / OpenAI]
    api <--> chat
    api --> db[(PostgreSQL)]
    chat --> redis[(Redis)]
    api --> queue[Celery / RabbitMQ]
    queue --> notify[SMS / Push Notification Webhooks]
```

## Documentation

- [Project brief](docs/PROJECT_BRIEF.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API guide](docs/API_GUIDE.md)
- [Development guide](docs/DEVELOPMENT.md)
- [Security and compliance notes](docs/SECURITY_AND_COMPLIANCE.md)

## Local Run

1. Copy `.env.example` to `.env`.
2. Start the stack:

```bash
docker compose up --build
```

3. Open the API docs:

```text
http://localhost:8080/docs
```

### Local API Only Without Docker

If Docker is not available, install the local dependency set and run against SQLite:

```bash
python -m pip install --target .deps -r requirements-local.txt
set PYTHONPATH=.deps
set DATABASE_URL=sqlite+aiosqlite:///./glycoguard-local.db
set ENVIRONMENT=local
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Key Endpoints

- `POST /api/v1/auth/register` creates a user with bcrypt password hashing.
- `POST /api/v1/auth/token` returns a JWT access token.
- `POST /api/v1/vitals` stores a vital record and schedules alert checks without blocking the patient response.
- `POST /api/v1/chat` checks emergency terms before any LLM call, then uses Redis context for lifestyle chat.
- `GET /health` reports API status.

## Safety Defaults

- Blood pressure `>= 180/120` is treated as hypertensive crisis.
- Glucose `>= 300 mg/dL` or `<= 54 mg/dL` is treated as critical.
- Heart rate `< 40` or `> 130` BPM is treated as critical.
- Emergency chat terms bypass the LLM and return a fixed emergency response.

## Tests

```bash
python -m pytest tests
```
