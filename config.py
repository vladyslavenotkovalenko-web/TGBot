import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

    # Налаштування промптів
    PROMPTS = {
        'random_fact': "Розкажи цікавий випадковий факт українською мовою. Факт має бути коротким, але пізнавальним.",
        'horoscope': "Напиши короткий позитивний гороскоп на сьогодні для знака {sign} українською мовою. 2-3 речення.",
        'quiz_question': "Створи одне цікаве питання з теми '{topic}' для квізу українською мовою.",
        'quiz_check': "Питання: {question}\nВідповідь: {answer}\n\nЦя відповідь правильна? Відповідай тільки 'Так' або 'Ні'.",
        'personality_einstein': "Ти Альберт Ейнштейн. Відповідай науковою: {message}",
        'personality_serduchka': "Ти Верка Сердючка - українська співачка відповідай з гумором  Користувач каже: {message}",
        'personality_klichko': "Ти Віталій Кличко - відповідай трохи туповато і з помилками: {message}"
    }

    # Теми квізу
    QUIZ_TOPICS = ["Історія", "Географія", "Наука", "Культура"]

    # Знаки зодіаку
    ZODIAC_SIGNS = [
        "♈️ Овен", "♉️ Телець", "♊️ Близнюки", "♋️ Рак",
        "♌️ Лев", "♍️ Діва", "♎️ Терези", "♏️ Скорпіон",
        "♐️ Стрілець", "♑️ Козеріг", "♒️ Водолій", "♓️ Риби"
    ]

    # Особистості
    PERSONALITIES = {
        "einstein": "🧠 Альберт Ейнштейн",
        "serduchka": "💃 Верка Сердючка",
        "klichko": "🥊 Віталій Кличко"
    }


def validate_config():
    if not Config.TELEGRAM_TOKEN:
        raise ValueError("TELEGRAM_TOKEN не знайдено в .env")
    if not Config.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY не знайдено в .env")


validate_config()