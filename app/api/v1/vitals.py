from datetime import UTC, datetime

from fastapi import APIRouter, BackgroundTasks, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.audit import AuditLog
from app.models.user import User
from app.models.vital import VitalRecord
from app.schemas.vitals import VitalCreate, VitalRead
from app.services.alerts import enqueue_vital_alert_check

router = APIRouter()


@router.post("", response_model=VitalRead, status_code=status.HTTP_201_CREATED)
async def create_vital(
    payload: VitalCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> VitalRecord:
    vital = VitalRecord(
        patient_id=current_user.id,
        systolic_bp=payload.systolic_bp,
        diastolic_bp=payload.diastolic_bp,
        glucose_mg_dl=payload.glucose_mg_dl,
        heart_rate_bpm=payload.heart_rate_bpm,
        temperature_c=payload.temperature_c,
        notes=payload.notes,
        measured_at=payload.measured_at or datetime.now(UTC),
    )
    db.add(vital)
    await db.flush()
    db.add(
        AuditLog(
            actor_user_id=current_user.id,
            action="vital.created",
            resource_type="vital_record",
            resource_id=vital.id,
            metadata_json={"source": "patient_app"},
        )
    )
    await db.commit()
    await db.refresh(vital)

    background_tasks.add_task(enqueue_vital_alert_check, vital.id, current_user.id, payload.model_dump(mode="json"))
    return vital
