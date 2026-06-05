import asyncio

from sqlalchemy.ext.asyncio import AsyncEngine

from app.models import Alert, AuditLog, User, VitalRecord
from app.models.audit import Base

_REGISTERED_MODELS = (Alert, AuditLog, User, VitalRecord)


async def init_db(engine: AsyncEngine, retries: int = 10, delay_seconds: float = 1.5) -> None:
    last_error: Exception | None = None
    for _ in range(retries):
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            return
        except Exception as exc:
            last_error = exc
            await asyncio.sleep(delay_seconds)
    if last_error is not None:
        raise last_error
