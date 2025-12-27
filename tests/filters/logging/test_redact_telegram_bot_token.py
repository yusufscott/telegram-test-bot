import logging
from telegram_test_bot.filters.logging.redact_telegram_bot_token import (
    RedactTelegramBotTokenFilter,
)


def test_token_is_redacted():
    filt = RedactTelegramBotTokenFilter()

    record = logging.LogRecord(
        name="test",
        level=logging.DEBUG,
        pathname=__file__,
        lineno=1,
        msg="https://api.telegram.org/bot123:ABC_DEF/sendMessage",
        args=(),
        exc_info=None,
    )

    filt.filter(record)

    assert "123:ABC_DEF" not in record.msg
    assert "[REDACTED:TOKEN]" in record.msg