from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
import uuid

from app.core.database import get_db
from app.api.deps import get_current_user
from app.schemas.session import SessionOut
from app.schemas.message import MessageCreate, MessageOut
from app.repositories.sessions import create_session, get_session_by_id
from app.repositories.messages import create_message, get_messages_by_session
from app.bot.logic import get_bot_response
from app.models.user import User

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/session", response_model=SessionOut)
async def create_chat_session(current_user: User = Depends(get_current_user), session: AsyncSession = Depends(get_db)):
    new_session = await create_session(session, current_user.id)
    return new_session

@router.post("/message", response_model=MessageOut)
async def send_message(
    message_data: MessageCreate,
    session_id: uuid.UUID = Query(...),
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    chat_session = await get_session_by_id(session, session_id)
    if chat_session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Сессия не найдена")
    if chat_session.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Доступ запрещен")
    user_message = await create_message(session, session_id, "user", message_data.text)
    bot_text = get_bot_response(message_data.text)
    bot_message = await create_message(session, session_id, "bot", bot_text)
    return bot_message

@router.get("/history/{session_id}", response_model=list[MessageOut])
async def get_chat_history(
    session_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    get_session = await get_session_by_id(session, session_id)
    if get_session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Сессия не найдена")
    if get_session.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Доступ запрещен")
    messages = await get_messages_by_session(session, session_id)
    return messages