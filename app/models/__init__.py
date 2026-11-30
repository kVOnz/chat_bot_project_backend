from app.models.user import User
from app.models.session import Session
from app.models.message import Message
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass