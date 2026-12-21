from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.bot.logic import get_bot_response
from app.api.routers import auth, chat

app = FastAPI(title="Chat Bot API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(chat.router)

# схемы
class MessageRequest(BaseModel):
    text: str

class MessageResponse(BaseModel):
    bot_reply: str

# эндпоинт
@app.post("/chat/message/demo", response_model=MessageResponse)
async def chat_message(request: MessageRequest):
    reply = get_bot_response(request.text)
    return MessageResponse(bot_reply=reply)