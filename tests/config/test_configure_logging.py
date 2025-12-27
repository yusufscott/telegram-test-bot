import logging

from telegram_test_bot.config import Settings, configure_logging


def test_configure_logging_applies_handlers(monkeypatch):
    # Settings needs this to initialize
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC_DEF")

    # Clear existing handlers so the assertion is meaningful
    root = logging.getLogger()
    root.handlers.clear()

    settings = Settings()
    configure_logging(settings)

    # After dictConfig, root should have at least one handler
    assert root.handlers
