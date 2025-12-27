from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from telegram_test_bot.filters.logging import RedactTelegramBotTokenFilter, UserContextFilter

from logging.config import dictConfig

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra="ignore",
    )

    telegram_bot_token: SecretStr = Field(validation_alias="BOT_TOKEN")

    @property
    def telegram_token(self) -> str:
        return self.telegram_bot_token.get_secret_value()
    
    debug: bool = Field(False, alias="DEBUG")
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        "INFO", alias="LOG_LEVEL"
    )

def configure_logging(settings: Settings) -> None:
    """
    Configure logging once at startup.
    - Uses dictConfig so it applies globally.
    - Keeps formatting consistent across the whole app
    
    :param settings: The application settings.
    :type settings: Settings
    """
    dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "standard": {
                    "format": (
                        "%(asctime)s %(levelname)s [%(name)s] "
                        "%(user_ctx)s"
                        "%(message)s"
                    ),
                },
            },
            "filters": {
                "redact_telegram_token": {"()": RedactTelegramBotTokenFilter},
                "user_context": {"()": UserContextFilter},
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "formatter": "standard",
                    "filters": [
                        "redact_telegram_token",
                        "user_context",
                    ],
                    "level": settings.log_level,
                }
            },
            "root": {"handlers": ["console"], "level": settings.log_level},
            "loggers": {
                "httpx": {"level": "WARNING"},
                "telegram": {"level": settings.log_level},
                "telegram.ext.ExtBot": {"level": "INFO"},
            },
        }
    )