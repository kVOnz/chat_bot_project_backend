from pydantic import BaseModel
import uuid
from datetime import datetime

class SessionBase(BaseModel):
    pass

class SessionCreate(BaseModel):
    user_id: uuid.UUID

class SessionOut(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    model_config = {"from_attributes": True}