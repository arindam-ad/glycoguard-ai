from app.services.thresholds import evaluate_vitals_thresholds


def test_hypertensive_crisis_threshold_triggers_alert() -> None:
    decision = evaluate_vitals_thresholds(systolic_bp=180, diastolic_bp=110)

    assert decision.triggered
    assert decision.severity == "critical"
    assert "Hypertensive crisis threshold reached." in decision.reasons


def test_critical_glucose_threshold_triggers_alert() -> None:
    decision = evaluate_vitals_thresholds(glucose_mg_dl=42)

    assert decision.triggered
    assert "Critical low glucose threshold reached." in decision.reasons


def test_normal_values_do_not_trigger_alert() -> None:
    decision = evaluate_vitals_thresholds(systolic_bp=120, diastolic_bp=80, glucose_mg_dl=105, heart_rate_bpm=72)

    assert not decision.triggered
    assert decision.severity == "normal"
