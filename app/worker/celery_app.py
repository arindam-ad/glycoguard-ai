from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "glycoguard",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["app.worker.tasks"],
)
