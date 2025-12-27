import logging

from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
)
from telegram.ext import (
    filters as tg_filters,
)

from telegram_test_bot.config import Settings
from telegram_test_bot.handlers import echo_msg, start_cmd

logger = logging.getLogger(__name__)


def register_handlers(app: Application) -> None:
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(MessageHandler(tg_filters.TEXT & ~tg_filters.COMMAND, echo_msg))


def build_app(settings: Settings) -> Application:
    logger.info("Building the Telegram Bot app.")
    app = ApplicationBuilder().token(settings.telegram_bot_token_value).build()

    register_handlers(app)

    return app
