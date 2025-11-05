import logging
import os


def setup_logging():
    """Налаштування логування"""
    if not os.path.exists('logs'):
        os.makedirs('logs')

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/bot.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger('TelegramBot')


logger = setup_logging()


def log_user_action(user_id, action, details=""):
    logger.info(f"USER {user_id} - {action} - {details}")


def log_error(user_id, error, context=""):
    logger.error(f"USER {user_id} - ERROR: {error} - Context: {context}")