def get_bot_response(user_message: str) -> str:
    """Простая логика ответов бота на основе ключевых слов"""
    message = user_message.lower().strip()
    
    if "привет" in message or "здравствуй" in message:
        return "Привет! Чем могу помочь?"
    elif "как дела" in message:
        return "У меня всё отлично! А у тебя?"
    elif "помощь" in message or "помоги" in message:
        return "Я бот-помощник. Задай мне любой вопрос!"
    elif "спасибо" in message:
        return "Пожалуйста! Рад помочь."
    elif "пока" in message or "до свидания" in message:
        return "До свидания! Хорошего дня!"
    else:
        # Ответ по умолчанию (требуется по ТЗ)
        return "Извини, я не понял вопрос. Попробуй переформулировать."