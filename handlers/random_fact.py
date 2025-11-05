from telebot import types
from config import Config
from openai_client import openai_client
from utils.logger import log_user_action


def handle_random_fact(message, bot):
    try:
        prompt = Config.PROMPTS['random_fact']
        fact = openai_client.get_completion(prompt)

        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(
            types.InlineKeyboardButton("🔁 Ще факт", callback_data="more_fact"),
            types.InlineKeyboardButton("📋 Меню", callback_data="menu")
        )

        bot.send_message(message.chat.id, fact, reply_markup=keyboard)
        log_user_action(message.chat.id, "RANDOM_FACT", "Requested")

    except Exception as e:
        bot.send_message(message.chat.id, "❌ Помилка. Спробуйте пізніше.")
        log_user_action(message.chat.id, "RANDOM_FACT_ERROR", str(e))


def handle_more_fact(call, bot):
    try:
        prompt = Config.PROMPTS['random_fact']
        fact = openai_client.get_completion(prompt)

        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(
            types.InlineKeyboardButton("🔁 Ще факт", callback_data="more_fact"),
            types.InlineKeyboardButton("📋 Меню", callback_data="menu")
        )

        bot.edit_message_text(fact, call.message.chat.id, call.message.message_id, reply_markup=keyboard)
        log_user_action(call.message.chat.id, "MORE_FACT", "Requested")

    except Exception as e:
        log_user_action(call.message.chat.id, "MORE_FACT_ERROR", str(e))