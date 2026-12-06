from pydantic import BaseModel, EmailStr, Field
import uuid

class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(min_length=2, max_length=100)

class UserCreate(UserBase):
    password: str = Field(min_length=10, max_length=128)

class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None

class UserOut(UserBase):
    id: uuid.UUID
    model_config = {"from_attributes": True}