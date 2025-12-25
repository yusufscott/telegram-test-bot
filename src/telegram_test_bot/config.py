from __future__ import annotations

# import logging
import os
from dataclasses import dataclass
from logging.config import dictConfig


def _env(key: str, default: str | None = None) -> str | None:
    val = os.getenv(key)
    return val if val is not None else default

def _env_bool(key: str, default: bool = False) -> bool:
    val = os.getenv(key)
    if val is None:
        return default
    return val.strip().lower() in {"1", "true", "t", "y", "on"}

@dataclass(frozen=True, slots=True)
class Settings:
    telegram_token: str
    debug: bool = False
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        token = _env("BOT_TOKEN")
        if not token:
            raise RuntimeError("BOT_TOKEN is not set!")
        debug = _env_bool("DEBUG", False)
        log_level = (_env("LOG_LEVEL", "DEBUG" if debug else "INFO") or "INFO").upper()
        return cls(telegram_token=token, debug=debug, log_level=log_level)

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
                    "format": "%(asctime)s %(levelname)s [%(name)s] %(message)s"
                }
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "formatter": "standard",
                    "level": settings.log_level,
                }
            },
            "root": {"handlers": ["console"], "level": settings.log_level},
            "loggers": {
                "httpx": {"level": "WARNING"},
                "telegram": {"level": settings.log_level}
            },
        }
    )