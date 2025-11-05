import telebot
from telebot import types

from config import Config
from utils.logger import logger, setup_logging
from utils.state_manager import state_manager

# Імпорт обробників
from handlers.start import handle_start, handle_help
from handlers.random_fact import handle_random_fact, handle_more_fact
from handlers.gpt_chat import handle_gpt_start, handle_gpt_message
from handlers.personality_chat import handle_personality_start, handle_personality_selection, handle_personality_message
from handlers.quiz import start_quiz, handle_topic_selection, handle_quiz_answer
from handlers.horoscope import handle_horoscope_start, handle_zodiac_selection

# Налаштування бота
bot = telebot.TeleBot(Config.TELEGRAM_TOKEN)
logger.info("🤖 Бот ініціалізовано")


class BotManager:
    def __init__(self):
        self.setup_handlers()

    def setup_handlers(self):
        """Налаштування обробників повідомлень"""

        # Команда /start
        @bot.message_handler(commands=['start'])
        def start_wrapper(message):
            handle_start(message, bot)

        # Команда /help
        @bot.message_handler(commands=['help'])
        def help_wrapper(message):
            handle_help(message, bot)

        # Текстові команди з клавіатури
        @bot.message_handler(func=lambda message: message.text == '🎲 Випадковий факт')
        def random_fact_wrapper(message):
            handle_random_fact(message, bot)

        @bot.message_handler(func=lambda message: message.text == '🤖 Чат з GPT')
        def gpt_wrapper(message):
            handle_gpt_start(message, bot)

        @bot.message_handler(func=lambda message: message.text == '👥 Розмова з особою')
        def talk_wrapper(message):
            handle_personality_start(message, bot)

        @bot.message_handler(func=lambda message: message.text == '🎯 Квіз')
        def quiz_wrapper(message):
            start_quiz(message, bot)

        @bot.message_handler(func=lambda message: message.text == '🔮 Гороскоп')
        def horoscope_wrapper(message):
            handle_horoscope_start(message, bot)

        @bot.message_handler(func=lambda message: message.text == 'ℹ️ Допомога')
        def help_button_wrapper(message):
            handle_help(message, bot)

        # Обробка callback'ів
        @bot.callback_query_handler(func=lambda call: True)
        def callback_wrapper(call):
            self.handle_callbacks(call)

        # Обробка текстових повідомлень
        @bot.message_handler(func=lambda message: True)
        def text_wrapper(message):
            self.handle_text_messages(message)

    def handle_callbacks(self, call):
        """Обробка callback-запитів"""
        try:
            chat_id = call.message.chat.id

            if call.data == "menu":
                handle_start(call.message, bot)

            elif call.data == "more_fact":
                handle_more_fact(call, bot)

            elif call.data.startswith("person_"):
                handle_personality_selection(call, bot)

            elif call.data.startswith("quiz_"):
                if call.data == "quiz_new":
                    start_quiz(call.message, bot)
                else:
                    handle_topic_selection(call, bot)

            elif call.data.startswith("horo_"):
                if call.data == "horo_new":
                    handle_horoscope_start(call.message, bot)
                else:
                    handle_zodiac_selection(call, bot)

        except Exception as e:
            logger.error(f"❌ Помилка обробки callback: {e}")
            try:
                bot.send_message(call.message.chat.id, "❌ Сталася помилка. Спробуйте ще раз.")
            except:
                pass

    def handle_text_messages(self, message):
        """Обробка текстових повідомлень"""
        try:
            chat_id = message.chat.id
            state = state_manager.get_state(chat_id)

            # Перевіряємо режими
            if state.get('mode') == 'gpt':
                handle_gpt_message(message, bot)
                return

            elif state.get('mode') == 'personality':
                handle_personality_message(message, bot)
                return

            elif state.get('mode') == 'quiz':
                if handle_quiz_answer(message, bot):
                    return

            # Якщо жоден режим не активний, пропонуємо меню
            handle_start(message, bot)

        except Exception as e:
            logger.error(f"❌ Помилка обробки тексту: {e}")
            bot.send_message(message.chat.id, "❌ Сталася помилка. Спробуйте ще раз.")

    def start_bot(self):
        """Запуск бота"""
        try:
            logger.info("🚀 Запуск бота...")
            print("🤖 Бот запускається...")

            bot.infinity_polling(timeout=60, long_polling_timeout=60)

        except Exception as e:
            logger.error(f"💥 Бот зупинився: {e}")
            print(f"❌ Бот зупинився через помилку: {e}")


# Запуск бота
if __name__ == '__main__':
    setup_logging()

    bot_manager = BotManager()
    bot_manager.start_bot()