from telegram_test_bot.app import build_app
from telegram_test_bot.config import Settings


def test_build_app_returns_application(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC")

    settings = Settings()
    app = build_app(settings)

    assert app is not None
