import httpx

from app.core.config import settings
from app.services.thresholds import evaluate_vitals_thresholds
from app.worker.celery_app import celery_app


def enqueue_vital_alert_check(vital_id: str, patient_id: str, vital_payload: dict) -> None:
    celery_app.send_task(
        "app.worker.tasks.check_vital_alerts",
        kwargs={"vital_id": vital_id, "patient_id": patient_id, "vital_payload": vital_payload},
    )


async def dispatch_external_notifications(alert_payload: dict) -> None:
    targets = [settings.alert_sms_webhook_url, settings.alert_push_webhook_url]
    async with httpx.AsyncClient(timeout=5) as client:
        for target in targets:
            if target:
                await client.post(target, json=alert_payload)


def build_alert_payload(vital_id: str, patient_id: str, vital_payload: dict) -> dict | None:
    decision = evaluate_vitals_thresholds(
        systolic_bp=vital_payload.get("systolic_bp"),
        diastolic_bp=vital_payload.get("diastolic_bp"),
        glucose_mg_dl=vital_payload.get("glucose_mg_dl"),
        heart_rate_bpm=vital_payload.get("heart_rate_bpm"),
    )
    if not decision.triggered:
        return None
    return {
        "vital_id": vital_id,
        "patient_id": patient_id,
        "severity": decision.severity,
        "reasons": list(decision.reasons),
        "vitals": vital_payload,
    }
