from __future__ import annotations

import logging
from telegram.ext import Application, filters, MessageHandler, ApplicationBuilder, CommandHandler

from telegram_test_bot.config import Settings
from telegram_test_bot.handlers.start import start
from telegram_test_bot.handlers.echo import echo

logger = logging.getLogger(__name__)


def build_app(settings: Settings) -> Application:
    logger.info("Building the Telegram Bot app.")
    app = ApplicationBuilder().token(settings.telegram_token).build()

    start_handler = CommandHandler('start', start)
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)

    app.add_handler(start_handler)
    app.add_handler(echo_handler)

    return app