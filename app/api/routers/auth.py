from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import create_access_token
from app.schemas.user import UserCreate, UserOut
from app.repositories.users import create_user, get_user_by_email, authenticate

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserOut)
async def register(user_data: UserCreate, session: AsyncSession = Depends(get_db)):
    existing_user = await get_user_by_email(session, user_data.email)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email уже зарегистрирован")
    user = await create_user(session, user_data)
    return user

@router.post("/login")
async def login(user_data: UserCreate, session: AsyncSession = Depends(get_db)):
    user = await authenticate(session, user_data.email, user_data.password)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Неверный email или пароль")
    token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}