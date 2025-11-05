from telebot import types
from config import Config
from openai_client import openai_client
from utils.logger import log_user_action


def handle_horoscope_start(message, bot):
    keyboard = types.InlineKeyboardMarkup(row_width=3)

    buttons = []
    for i, sign in enumerate(Config.ZODIAC_SIGNS):
        buttons.append(types.InlineKeyboardButton(sign, callback_data=f"horo_{i}"))

    for i in range(0, len(buttons), 3):
        row = buttons[i:i + 3]
        keyboard.add(*row)

    bot.send_message(message.chat.id,
                     "🔮 Обери свій знак зодіаку:",
                     reply_markup=keyboard)
    log_user_action(message.chat.id, "HOROSCOPE_START", "Horoscope selection")


def handle_zodiac_selection(call, bot):
    chat_id = call.message.chat.id
    sign_index = int(call.data.replace("horo_", ""))
    sign_name = Config.ZODIAC_SIGNS[sign_index].split(' ')[1]  # Беремо тільки назву

    prompt = Config.PROMPTS['horoscope'].format(sign=sign_name)
    horoscope_text = openai_client.get_completion(prompt)

    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(
        types.InlineKeyboardButton("🔄 Інший знак", callback_data="horo_new"),
        types.InlineKeyboardButton("📋 Меню", callback_data="menu")
    )

    bot.edit_message_text(
        f"🔮 Гороскоп для {Config.ZODIAC_SIGNS[sign_index]}:\n\n{horoscope_text}",
        chat_id, call.message.message_id, reply_markup=keyboard
    )
    log_user_action(chat_id, "HOROSCOPE_SELECTED", sign_name)