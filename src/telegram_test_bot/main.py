from __future__ import annotations

from telegram_test_bot.app import build_app
from telegram_test_bot.config import Settings, configure_logging


def main() -> None:
    settings = Settings()
    configure_logging(settings)

    app = build_app(settings)
    app.run_polling()

if __name__ == "__main__":
    main()