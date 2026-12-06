from pydantic import BaseModel, Field
import uuid
from datetime import datetime

class MessageBase(BaseModel):
    sender: str = Field(min_length=1, max_length=10)
    text: str = Field(min_length=1, max_length=4096)

class MessageCreate(BaseModel):
    text: str = Field(min_length=1, max_length=4096)

class MessageOut(BaseModel):
    id: uuid.UUID
    session_id: uuid.UUID
    sender: str
    text: str
    created_at: datetime
    model_config = {"from_attributes": True}