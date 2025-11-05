from telebot import types
from config import Config
from openai_client import openai_client
from utils.state_manager import state_manager
from utils.logger import log_user_action


def handle_personality_start(message, bot):
    keyboard = types.InlineKeyboardMarkup()
    for key, value in Config.PERSONALITIES.items():
        keyboard.add(types.InlineKeyboardButton(value, callback_data=f"person_{key}"))

    bot.send_message(message.chat.id,
                     "👥 Обери особу для розмови:",
                     reply_markup=keyboard)
    log_user_action(message.chat.id, "PERSONALITY_START", "Personality selection")


def handle_personality_selection(call, bot):
    chat_id = call.message.chat.id
    personality = call.data.replace("person_", "")

    state_manager.set_state(chat_id, {
        'mode': 'personality',
        'personality': personality
    })

    personality_name = Config.PERSONALITIES.get(personality, "Особа")
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("📋 Меню", callback_data="menu"))

    bot.edit_message_text(
        f"👥 Тепер ви спілкуєтесь з {personality_name}!\n"
        f"Напишіть будь-яке повідомлення для розмови.",
        chat_id, call.message.message_id, reply_markup=keyboard
    )
    log_user_action(chat_id, "PERSONALITY_SELECTED", personality)


def handle_personality_message(message, bot):
    user_id = message.chat.id
    state = state_manager.get_state(user_id)
    personality = state.get('personality')

    try:
        prompt_template = Config.PROMPTS[f'personality_{personality}']
        prompt = prompt_template.format(message=message.text)

        response = openai_client.get_completion(prompt, temperature=0.8)

        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton("📋 Меню", callback_data="menu"))

        bot.send_message(user_id, response, reply_markup=keyboard)
        log_user_action(user_id, "PERSONALITY_MESSAGE", f"Personality: {personality}")

    except Exception as e:
        bot.send_message(user_id, "❌ Помилка при обробці повідомлення.")
        log_user_action(user_id, "PERSONALITY_MESSAGE_ERROR", str(e))