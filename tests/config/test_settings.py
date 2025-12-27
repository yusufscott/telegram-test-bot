import os
import pytest
from telegram_test_bot.config import Settings


def test_settings_reads_token_from_env(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC")

    settings = Settings()

    assert settings.telegram_bot_token_value == "123:ABC"


def test_default_log_level_is_info(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC")

    settings = Settings()

    assert settings.log_level == "INFO"