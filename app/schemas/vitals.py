from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class VitalCreate(BaseModel):
    systolic_bp: int | None = Field(default=None, ge=40, le=260)
    diastolic_bp: int | None = Field(default=None, ge=30, le=180)
    glucose_mg_dl: int | None = Field(default=None, ge=20, le=700)
    heart_rate_bpm: int | None = Field(default=None, ge=20, le=240)
    temperature_c: float | None = Field(default=None, ge=30, le=45)
    notes: str | None = Field(default=None, max_length=500)
    measured_at: datetime | None = None

    @model_validator(mode="after")
    def require_one_vital(self) -> "VitalCreate":
        values = [
            self.systolic_bp,
            self.diastolic_bp,
            self.glucose_mg_dl,
            self.heart_rate_bpm,
            self.temperature_c,
        ]
        if all(value is None for value in values):
            raise ValueError("At least one vital value is required.")
        return self


class VitalRead(BaseModel):
    id: str
    patient_id: str
    systolic_bp: int | None
    diastolic_bp: int | None
    glucose_mg_dl: int | None
    heart_rate_bpm: int | None
    temperature_c: float | None
    measured_at: datetime

    model_config = ConfigDict(from_attributes=True)
