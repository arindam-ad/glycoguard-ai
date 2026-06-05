# Security And Compliance Notes

GlycoGuard AI handles sensitive health-related data. The current implementation is a backend scaffold and should be hardened before production use.

## Implemented Foundations

- Password hashing uses bcrypt through Passlib.
- Authenticated routes use JWT bearer tokens.
- Pydantic validates inbound request shapes.
- Database modifications are designed to create audit records.
- Emergency chat phrases bypass the LLM and return deterministic safety messaging.
- Secrets are configured through environment variables.

## Production Requirements

- Enforce HTTPS at the gateway.
- Use a strong `SECRET_KEY` and rotate it through a controlled process.
- Store production secrets in a secret manager, not in `.env` files.
- Add rate limiting for auth, vitals ingestion, and chat endpoints.
- Add structured logging without protected health information in logs.
- Add centralized audit log retention and tamper-evidence controls.
- Configure database backups and restore drills.
- Add role-based access control for doctor/admin workflows.
- Add patient consent, data deletion, and data export workflows if required by regulation.
- Add alert acknowledgement and escalation tracking.

## Compliance Discussion Areas

For India DPDP Act, HIPAA, or similar requirements, confirm:

- Data residency and hosting jurisdiction.
- Legal basis and consent for processing health data.
- Retention period for health records and audit logs.
- Access controls and administrator privileges.
- Breach notification process.
- Vendor contracts for LLM, SMS, push, hosting, and observability providers.
- Whether LLM prompts may contain health data and what retention the provider applies.

## AI Safety Boundaries

The chat assistant should:

- Provide lifestyle support only.
- Avoid diagnosis, prescription, or emergency triage beyond directing the user to urgent care.
- Avoid replacing the patient's doctor.
- Keep emergency bypass checks ahead of any LLM call.
- Preserve a clear system prompt and review it before production launch.

## Alert Safety Boundaries

Critical alert detection should:

- Be tested independently from the LLM.
- Avoid depending on external providers before responding to the patient.
- Retry notification delivery.
- Record delivery outcomes.
- Notify doctors through approved channels only.
