from __future__ import annotations

import logging
from telegram.ext import Application, filters, MessageHandler, ApplicationBuilder, CommandHandler

from telegram_test_bot.config import Settings
from telegram_test_bot.handlers import start_cmd, echo_msg

logger = logging.getLogger(__name__)


def register_handlers(app: Application) -> None:
    app.add_handler(CommandHandler('start', start_cmd))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), echo_msg))

def build_app(settings: Settings) -> Application:
    logger.info("Building the Telegram Bot app.")
    app = ApplicationBuilder().token(settings.telegram_token).build()

    register_handlers(app)

    return app