import logging

from telegram_test_bot.config import configure_logging


def test_configure_logging_applies_handlers(settings):
    # Clear existing handlers so the assertion is meaningful
    root = logging.getLogger()
    root.handlers.clear()

    configure_logging(settings)

    # After dictConfig, root should have at least one handler
    assert root.handlers
