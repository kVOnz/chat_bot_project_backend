from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.session import Session
import uuid

async def create_session(session: AsyncSession, user_id: uuid.UUID) -> Session:
    new_session = Session(user_id=user_id)
    session.add(new_session)
    await session.commit()
    await session.refresh(new_session)
    return new_session

async def get_session_by_id(session: AsyncSession, session_id: uuid.UUID) -> Session | None:
    query = select(Session).where(Session.id == session_id)
    result = await session.execute(query)
    return result.scalar_one_or_none()

async def get_sessions_by_user(session: AsyncSession, user_id: uuid.UUID) -> list[Session]:
    query = select(Session).where(Session.user_id == user_id)
    result = await session.execute(query)
    return list(result.scalars().all())