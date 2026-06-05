import asyncio

from app.services.alerts import build_alert_payload, dispatch_external_notifications
from app.worker.celery_app import celery_app


@celery_app.task(name="app.worker.tasks.check_vital_alerts")
def check_vital_alerts(vital_id: str, patient_id: str, vital_payload: dict) -> dict:
    alert_payload = build_alert_payload(vital_id, patient_id, vital_payload)
    if alert_payload is None:
        return {"alert_created": False}

    asyncio.run(dispatch_external_notifications(alert_payload))
    return {"alert_created": True, "alert": alert_payload}
