from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Chat Bot API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    text: str

class MessageResponse(BaseModel):
    bot_reply: str

# эндпоинт, к которому стучится фронт
@app.post("/chat/message", response_model=MessageResponse)
async def chat_message(request: MessageRequest):
    text = request.text.lower()
    
    if 'привет' in text or 'здравствуй' in text:
        reply = 'Здравствуйте! Чем могу помочь?'
    elif 'тариф' in text or 'цена' in text:
        reply = 'Тарифы:\n- Базовый (100 Мбит/с) — 500р/мес\n- Оптимальный (300 Мбит/с) — 800р/мес\n- Максимальный (1 Гбит/с) — 1200р/мес'
    elif 'не работает' in text or 'проблем' in text:
        reply = 'Проверьте:\n1) Индикатор на роутере\n2) Кабель\n3) Перезагрузите роутер'
    elif 'скорость' in text or 'тормозит' in text:
        reply = 'Проверьте скорость интернета на speedtest.net. Норма для тарифа от 70 Мбит/c'
    elif 'роутер' in text or 'wi-fi' in text:
        reply = 'Попробуйте:\n1) Перезагрузить роутер\n2) Проверить кабель\n3) Сменить канал wi-fi'
    elif 'время' in text or 'который час' in text:
        reply = 'Сейчас самое время сделать перерыв'
    elif 'оплат' in text:
        reply = 'Оплатить можно через личный кабинет, приложение или через банки-партнеры'
    elif 'баланс' in text:
        reply = 'Баланс можно посмотреть в личном кабинете'
    elif 'спасибо' in text or 'благодар' in text:
        reply = 'Обращайтесь!'
    else:
        reply = 'Извините, я не понял вопрос. Попробуйте переформулировать.'
    
    return MessageResponse(bot_reply=reply)