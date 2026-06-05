from langchain_openai import ChatOpenAI
from redis.asyncio import Redis

from app.core.config import settings
from app.schemas.chat import ChatResponse
from app.services.chat_guardrails import EMERGENCY_RESPONSE, contains_emergency_terms

SYSTEM_PROMPT = """You are GlycoGuard AI, a lifestyle support assistant for diabetes and cardiovascular wellness.
Do not diagnose, prescribe, or override a clinician. Keep answers practical, safe, and brief.
For emergency symptoms, tell the user to contact emergency services immediately.
"""


async def answer_lifestyle_question(user_id: str, message: str) -> ChatResponse:
    if contains_emergency_terms(message):
        return ChatResponse(response=EMERGENCY_RESPONSE, emergency_detected=True, llm_used=False)

    history = await _get_recent_chat_history(user_id)
    response = await _call_llm(message=message, history=history)
    await _save_chat_turn(user_id=user_id, message=message, response=response)
    return ChatResponse(response=response, emergency_detected=False, llm_used=bool(settings.openai_api_key))


async def _get_recent_chat_history(user_id: str) -> list[str]:
    redis = Redis.from_url(settings.redis_url, decode_responses=True)
    try:
        return await redis.lrange(f"chat:{user_id}", -10, -1)
    finally:
        await redis.aclose()


async def _save_chat_turn(user_id: str, message: str, response: str) -> None:
    redis = Redis.from_url(settings.redis_url, decode_responses=True)
    try:
        key = f"chat:{user_id}"
        await redis.rpush(key, f"user: {message}", f"assistant: {response}")
        await redis.ltrim(key, -10, -1)
        await redis.expire(key, 60 * 60 * 24 * 14)
    finally:
        await redis.aclose()


async def _call_llm(message: str, history: list[str]) -> str:
    if not settings.openai_api_key:
        return (
            "I can help with general lifestyle guidance, but no LLM key is configured yet. "
            "For now: track meals, hydration, glucose readings, activity, sleep, and follow your doctor's care plan."
        )

    llm = ChatOpenAI(model=settings.llm_model, api_key=settings.openai_api_key, temperature=0.2)
    prompt = [
        ("system", SYSTEM_PROMPT),
        ("human", "\n".join([*history, f"user: {message}"])),
    ]
    result = await llm.ainvoke(prompt)
    return str(result.content)
