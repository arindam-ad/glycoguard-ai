from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import answer_lifestyle_question

router = APIRouter()


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest, current_user: User = Depends(get_current_user)) -> ChatResponse:
    return await answer_lifestyle_question(user_id=current_user.id, message=payload.message)
