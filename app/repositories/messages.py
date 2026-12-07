from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.message import Message
import uuid

async def create_message(session: AsyncSession, 
                        session_id: uuid.UUID, 
                        sender: str, 
                        text: str) -> Message:
        new_message = Message(
            session_id=session_id,
            sender=sender,
            text=text
        )
        session.add(new_message)
        await session.commit()
        await session.refresh(new_message)
        return new_message

async def get_messages_by_session(session: AsyncSession, session_id: uuid.UUID) -> list[Message]:
        query = select(Message).where(Message.session_id == session_id).order_by(Message.created_at)
        result = await session.execute(query)
        return list(result.scalars().all())

async def get_message_by_id(session: AsyncSession, message_id: uuid.UUID) -> Message | None:
        query = select(Message).where(Message.id == message_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()