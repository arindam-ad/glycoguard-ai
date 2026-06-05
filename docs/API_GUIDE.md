# API Guide

Base URL in Docker:

```text
http://localhost:8080
```

Base URL in current local demo run:

```text
http://127.0.0.1:8010
```

Interactive docs:

```text
/docs
```

## Health

```http
GET /health
```

Response:

```json
{
  "status": "ok",
  "service": "GlycoGuard AI"
}
```

## Register User

```http
POST /api/v1/auth/register
Content-Type: application/json
```

```json
{
  "email": "patient@example.com",
  "full_name": "Patient One",
  "password": "StrongPass123",
  "role": "patient"
}
```

## Login

```http
POST /api/v1/auth/token
Content-Type: application/x-www-form-urlencoded
```

Form fields:

```text
username=patient@example.com
password=StrongPass123
```

Use the returned bearer token for authenticated routes.

## Submit Vitals

```http
POST /api/v1/vitals
Authorization: Bearer <token>
Content-Type: application/json
```

```json
{
  "systolic_bp": 181,
  "diastolic_bp": 110,
  "glucose_mg_dl": 145,
  "heart_rate_bpm": 88,
  "temperature_c": 36.8,
  "notes": "Morning reading"
}
```

Critical thresholds currently include:

- Blood pressure: systolic `>= 180` or diastolic `>= 120`.
- Glucose: `>= 300 mg/dL` or `<= 54 mg/dL`.
- Heart rate: `< 40` or `> 130 BPM`.

## Chat

```http
POST /api/v1/chat
Authorization: Bearer <token>
Content-Type: application/json
```

```json
{
  "message": "Can I walk after dinner to manage glucose?"
}
```

Emergency examples such as chest pain, stroke symptoms, fainting, severe breathlessness, or dangerous readings return a fixed emergency message without calling the LLM.

## Notes For Integrators

- All protected endpoints require JWT bearer auth.
- Use HTTPS in production behind the gateway.
- Do not send secrets in client-visible logs.
- Treat AI responses as lifestyle support, not medical diagnosis.
