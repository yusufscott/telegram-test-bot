import logging
import pytest

from telegram_test_bot.filters.logging.redact_telegram_bot_token import (
    RedactTelegramBotTokenFilter,
)


def make_record(msg, args=()):
    return logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg=msg,
        args=args,
        exc_info=None,
    )


def test_redacts_token_in_msg_and_message_attr():
    f = RedactTelegramBotTokenFilter()
    token = "123:ABC_defGHI"
    url = f"https://api.telegram.org/bot{token}/getMe"

    r = make_record(url)
    # exercise the `record.message` attribute branch too
    r.message = f"https://api.telegram.org/file/bot{token}/photos/1.jpg"

    f.filter(r)

    assert token not in r.msg
    assert "REDACTED:TOKEN" in r.msg
    assert token not in r.message
    assert "REDACTED:TOKEN" in r.message


def test_redacts_token_in_tuple_args():
    f = RedactTelegramBotTokenFilter()
    token = "123:ABC_defGHI"
    url = f"https://api.telegram.org/bot{token}/getMe"

    r = make_record("URL: %s", args=(url, "ok", 123))

    f.filter(r)

    assert token not in str(r.args)
    assert "REDACTED:TOKEN" in str(r.args)


def test_redacts_token_in_dict_args():
    f = RedactTelegramBotTokenFilter()
    token = "123:ABC_defGHI"
    url = f"https://api.telegram.org/bot{token}/getMe"

    r = make_record("URL: %(u)s", args={"u": url, "n": 5})

    f.filter(r)

    assert token not in str(r.args)
    assert "REDACTED:TOKEN" in str(r.args)


def test_redacts_token_in_scalar_args():
    """
    Covers the non-tuple/non-dict path in _sanitize_args (returns scrub(args)).
    """
    f = RedactTelegramBotTokenFilter()
    token = "123:ABC_defGHI"
    url = f"https://api.telegram.org/bot{token}/getMe"

    r = make_record("%s", args=url)

    f.filter(r)

    assert token not in str(r.args)
    assert "REDACTED:TOKEN" in str(r.args)


def test_does_not_crash_or_change_non_string_msg():
    """
    Covers the branch where record.msg is not a string.
    """
    f = RedactTelegramBotTokenFilter()
    r = make_record(12345)

    f.filter(r)

    assert r.msg == 12345


def test_regex_is_case_insensitive_and_handles_file_prefix():
    f = RedactTelegramBotTokenFilter()
    token = "123:ABC_defGHI"
    url = f"HTTPS://API.TELEGRAM.ORG/FILE/BOT{token}/photos/1.jpg"

    r = make_record(url)

    f.filter(r)

    assert token not in r.msg
    assert "REDACTED:TOKEN" in r.msg
