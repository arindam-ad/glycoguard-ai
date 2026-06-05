from datetime import UTC, datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.audit import Base


class VitalRecord(Base):
    __tablename__ = "vital_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    patient_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True, nullable=False)
    systolic_bp: Mapped[int] = mapped_column(Integer, nullable=True)
    diastolic_bp: Mapped[int] = mapped_column(Integer, nullable=True)
    glucose_mg_dl: Mapped[int] = mapped_column(Integer, nullable=True)
    heart_rate_bpm: Mapped[int] = mapped_column(Integer, nullable=True)
    temperature_c: Mapped[float] = mapped_column(Numeric(4, 1), nullable=True)
    notes: Mapped[str] = mapped_column(String(500), nullable=True)
    measured_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))

    patient = relationship("User", back_populates="vitals")
    alerts = relationship("Alert", back_populates="vital")


class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    vital_id: Mapped[str] = mapped_column(String(36), ForeignKey("vital_records.id"), index=True)
    patient_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    severity: Mapped[str] = mapped_column(String(40), nullable=False)
    reason: Mapped[str] = mapped_column(String(255), nullable=False)
    delivery_status: Mapped[str] = mapped_column(String(40), nullable=False, default="queued")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))

    vital = relationship("VitalRecord", back_populates="alerts")
