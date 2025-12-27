from __future__ import annotations

import logging
import re


_TELEGRAM_BOT_URL_TOKEN_RE = re.compile(
    r"(https?://api\.telegram\.org/(?:file/)?bot)([^/\s\"'>]+)",
    flags=re.IGNORECASE,
)

_REPLACEMENT = r"\1[REDACTED:TOKEN]"


class RedactTelegramBotTokenFilter(logging.Filter):
    """
    Redacts bot tokens embedded in Telegram Bot API URLs produced by python-telegram-bot.
    Works even if you don't know the token, and regardless of mixed case/numbers.
    """

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = _TELEGRAM_BOT_URL_TOKEN_RE.sub(_REPLACEMENT, record.msg)

        if record.args:
            record.args = self._sanitize_args(record.args)

        msg = getattr(record, "message", None)
        if isinstance(msg, str):
            record.message = _TELEGRAM_BOT_URL_TOKEN_RE.sub(_REPLACEMENT, msg)

        return True
    
    @staticmethod
    def _sanitize_args(args):
        def scrub(v):
            if isinstance(v, str):
                return _TELEGRAM_BOT_URL_TOKEN_RE.sub(_REPLACEMENT, v)
            return v
        
        if isinstance(args, tuple):
            return tuple(scrub(v) for v in args)
        if isinstance(args, dict):
            return{k: scrub(v) for k, v in args.items()}
        return scrub(args)