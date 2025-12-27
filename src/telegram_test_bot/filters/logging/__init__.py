from .redact_telegram_bot_token import RedactTelegramBotTokenFilter
from .user_context import UserContextFilter

# TODO: Ask about registry list
# import logging
# from typing import Type

# FILTERS: list[Type[logging.Filter]] = [RedactTelegramBotTokenFilter, UserContextFilter]

__all__ = [
    "RedactTelegramBotTokenFilter",
    "UserContextFilter",
]
