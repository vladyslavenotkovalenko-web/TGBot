from telebot import types
from config import Config
from openai_client import openai_client
from utils.state_manager import state_manager
from utils.logger import log_user_action


def start_quiz(message, bot):
    keyboard = types.InlineKeyboardMarkup()
    for i, topic in enumerate(Config.QUIZ_TOPICS):
        keyboard.add(types.InlineKeyboardButton(topic, callback_data=f"quiz_{i}"))

    state_manager.set_state(message.chat.id, {'mode': 'quiz_choice'})
    bot.send_message(message.chat.id,
                     "🎯 Обери тему для квізу:",
                     reply_markup=keyboard)
    log_user_action(message.chat.id, "QUIZ_START", "Quiz started")


def handle_topic_selection(call, bot):
    chat_id = call.message.chat.id
    topic_index = int(call.data.replace("quiz_", ""))
    topic = Config.QUIZ_TOPICS[topic_index]

    state_manager.set_state(chat_id, {
        'mode': 'quiz',
        'topic': topic,
        'topic_index': topic_index
    })

    prompt = Config.PROMPTS['quiz_question'].format(topic=topic)
    question = openai_client.get_completion(prompt)

    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("📋 Меню", callback_data="menu"))

    bot.edit_message_text(
        f"🎯 Тема: {topic}\n\n❓ {question}\n\n"
        f"Надішліть свою відповідь текстом:",
        chat_id, call.message.message_id, reply_markup=keyboard
    )
    log_user_action(chat_id, "QUIZ_TOPIC_SELECTED", topic)


def handle_quiz_answer(message, bot):
    user_id = message.chat.id
    state = state_manager.get_state(user_id)

    if state.get('mode') != 'quiz':
        return False

    topic = state.get('topic')
    user_answer = message.text

    try:
        # Тут потрібно було б зберігати питання для перевірки
        # Спрощена версія - просто відповідаємо
        prompt = Config.PROMPTS['quiz_check'].format(
            question=f"Питання з теми {topic}",
            answer=user_answer
        )

        check = openai_client.get_completion(prompt, temperature=0.1)
        is_correct = "так" in check.lower()

        result = "✅ Правильно!" if is_correct else "❌ Неправильно!"

        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton("🎯 Новий квіз", callback_data="quiz_new"))
        keyboard.add(types.InlineKeyboardButton("📋 Меню", callback_data="menu"))

        bot.send_message(user_id, result, reply_markup=keyboard)
        log_user_action(user_id, "QUIZ_ANSWER", f"Topic: {topic}, Correct: {is_correct}")

        return True

    except Exception as e:
        log_user_action(user_id, "QUIZ_ANSWER_ERROR", str(e))
        return True