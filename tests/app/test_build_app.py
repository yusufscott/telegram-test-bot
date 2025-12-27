from telegram_test_bot.app import build_app


def test_build_app_returns_application(settings):
    app = build_app(settings)
    assert app is not None
