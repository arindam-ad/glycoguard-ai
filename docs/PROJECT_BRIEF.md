# GlycoGuard AI Project Brief

GlycoGuard AI is a health-support backend for diabetes and cardiovascular wellness workflows. The current codebase is a FastAPI scaffold that separates critical vitals ingestion from conversational AI features so high-volume chat traffic does not interfere with doctor alerting.

## Product Goals

- Let patients submit vitals from a mobile app.
- Persist health records and audit events reliably.
- Detect critical vitals quickly and enqueue doctor notifications.
- Offer guardrailed lifestyle chat for non-emergency questions.
- Provide a backend foundation that can support a doctor dashboard and mobile clients.

## Current Scope

The repository currently includes:

- JWT authentication endpoints.
- User registration with bcrypt password hashing.
- Vitals ingestion endpoint.
- Emergency threshold evaluation service.
- Celery task hook for async alerts.
- Redis-backed chat context service.
- Emergency phrase detection that bypasses LLM calls.
- Docker Compose stack for API, worker, PostgreSQL, Redis, RabbitMQ, and Nginx.
- Local demo run path for machines without Docker.
- Focused tests for safety threshold and chat guardrail logic.

## Current Non-Goals

- This is not a certified medical device.
- The assistant does not diagnose, prescribe, or replace a doctor.
- Notification webhooks are stubs until SMS/push providers are selected.
- The mobile app and doctor dashboard are not yet implemented in this repo.

## Suggested Discussion Topics

- Patient and doctor role model details.
- Alert escalation policies and acknowledgement workflow.
- SMS/push provider selection.
- Hosting target and data residency requirements.
- Whether HIPAA, Indian DPDP Act, or other compliance controls are mandatory for launch.
- LLM provider, retention policy, and prompt review process.
