from telebot import types
from utils.logger import log_user_action
from utils.state_manager import state_manager


def handle_start(message, bot):
    user_id = message.chat.id
    state_manager.clear_state(user_id)

    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row('🎲 Випадковий факт', '🤖 Чат з GPT')
    keyboard.row('👥 Розмова з особою', '🎯 Квіз')
    keyboard.row('🔮 Гороскоп', 'ℹ️ Допомога')

    welcome_text = (
        "👋 Вітаю! Я ваш ChatGPT бот.\n\n"
        "✨ *Доступні функції:*\n"
        "• 🎲 Випадковий факт\n"
        "• 🤖 Чат з GPT\n"
        "• 👥 Розмова з особою\n"
        "• 🎯 Квіз\n"
        "• 🔮 Гороскоп\n\n"
        "Обери опцію нижче 👇"
    )

    bot.send_message(user_id, welcome_text, reply_markup=keyboard, parse_mode='Markdown')
    log_user_action(user_id, "START", "Bot started")


def handle_help(message, bot):
    help_text = (
        "📖 *Довідка по командам:*\n\n"
        "*/start* - Головне меню\n"
        "*/help* - Ця довідка\n"
        "*/gpt* - Чат з ChatGPT\n"
        "*/quiz* - Почати квіз\n"
        "*/horoscope* - Гороскоп\n\n"
        "💡 *Порада:* Бот краще працює з короткими запитами!"
    )

    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')
    log_user_action(message.chat.id, "HELP", "Help requested")