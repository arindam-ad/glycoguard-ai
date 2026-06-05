import re

EMERGENCY_RESPONSE = (
    "This may be urgent. Please contact your doctor or local emergency services now. "
    "If you have chest pain, severe breathlessness, fainting, stroke symptoms, or very high blood pressure, "
    "do not wait for chat guidance."
)

EMERGENCY_PATTERNS = (
    r"\bchest pain\b",
    r"\bcan't breathe\b",
    r"\bcannot breathe\b",
    r"\bshortness of breath\b",
    r"\bfaint(?:ed|ing)?\b",
    r"\bstroke\b",
    r"\bseizure\b",
    r"\bblood pressure\b.*\b(?:180|190|200|210|220)\b",
    r"\b(?:300|400|500)\b.*\b(?:sugar|glucose)\b",
    r"\b(?:sugar|glucose)\b.*\b(?:300|400|500)\b",
)


def contains_emergency_terms(message: str) -> bool:
    normalized = message.lower()
    return any(re.search(pattern, normalized) for pattern in EMERGENCY_PATTERNS)
