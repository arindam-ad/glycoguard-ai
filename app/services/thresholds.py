from dataclasses import dataclass


@dataclass(frozen=True)
class AlertDecision:
    triggered: bool
    severity: str
    reasons: tuple[str, ...]


def evaluate_vitals_thresholds(
    *,
    systolic_bp: int | None = None,
    diastolic_bp: int | None = None,
    glucose_mg_dl: int | None = None,
    heart_rate_bpm: int | None = None,
) -> AlertDecision:
    reasons: list[str] = []

    if systolic_bp is not None and diastolic_bp is not None:
        if systolic_bp >= 180 or diastolic_bp >= 120:
            reasons.append("Hypertensive crisis threshold reached.")

    if glucose_mg_dl is not None:
        if glucose_mg_dl >= 300:
            reasons.append("Critical high glucose threshold reached.")
        elif glucose_mg_dl <= 54:
            reasons.append("Critical low glucose threshold reached.")

    if heart_rate_bpm is not None and (heart_rate_bpm < 40 or heart_rate_bpm > 130):
        reasons.append("Critical heart rate threshold reached.")

    return AlertDecision(
        triggered=bool(reasons),
        severity="critical" if reasons else "normal",
        reasons=tuple(reasons),
    )
