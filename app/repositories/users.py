from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password, verify_password
import uuid

async def create_user(session: AsyncSession, user_create: UserCreate) -> User | None:
    user = User(
        email=user_create.email,
        password_hash=hash_password(user_create.password)
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

async def get_user_by_email(session: AsyncSession, email: str) -> User | None:
    query = select(User).where(User.email == email)
    result = await session.execute(query)
    return result.scalar_one_or_none()

async def get_user_by_id(session: AsyncSession, user_id: uuid.UUID) -> User | None:
    query = select(User).where(User.id == user_id)
    result = await session.execute(query)
    return result.scalar_one_or_none()

async def update_user(session: AsyncSession, user_db: User, user_update: UserUpdate) -> User | None:
    update_data = user_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if field == "password":
            user_db.password_hash = hash_password(value)
        else:
            setattr(user_db, field, value)
    session.add(user_db)
    await session.commit()
    await session.refresh(user_db)
    return user_db

async def authenticate(session: AsyncSession, email: str, password: str) -> User | None:
    user = await get_user_by_email(session, email)
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user