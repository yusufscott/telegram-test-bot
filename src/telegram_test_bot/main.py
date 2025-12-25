from __future__ import annotations

from telegram_test_bot.bot import build_app
from telegram_test_bot.config import Settings, configure_logging


def main() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        load_dotenv = None
    
    if load_dotenv:
        load_dotenv()

    settings = Settings.from_env()
    configure_logging(settings)

    app = build_app(settings)
    app.run_polling()

if __name__ == "__main__":
    main()