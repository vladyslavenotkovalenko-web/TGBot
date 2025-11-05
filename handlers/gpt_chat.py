from openai_client import openai_client
from utils.state_manager import state_manager
from utils.logger import log_user_action


def handle_gpt_start(message, bot):
    state_manager.set_state(message.chat.id, {'mode': 'gpt'})
    bot.send_message(message.chat.id,
                     "💬 Режим чату з ChatGPT активовано! Напишіть ваше повідомлення.\n"
                     "Для виходу напишіть /start")
    log_user_action(message.chat.id, "GPT_START", "Chat mode activated")


def handle_gpt_message(message, bot):
    user_id = message.chat.id

    try:
        response = openai_client.get_completion(message.text)
        bot.send_message(user_id, response)
        log_user_action(user_id, "GPT_MESSAGE", f"Query: {message.text[:50]}...")

    except Exception as e:
        bot.send_message(user_id, "❌ Помилка при обробці запиту.")
        log_user_action(user_id, "GPT_MESSAGE_ERROR", str(e))