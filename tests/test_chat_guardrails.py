from app.services.chat_guardrails import contains_emergency_terms


def test_detects_emergency_chat_terms() -> None:
    assert contains_emergency_terms("My blood pressure is 190/125 and I have chest pain")


def test_allows_non_emergency_lifestyle_question() -> None:
    assert not contains_emergency_terms("Can I walk after dinner to manage glucose?")
