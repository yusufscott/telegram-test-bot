import logging
from telegram_test_bot.filters.logging.user_context import UserContextFilter


def make_record(**extra):
    r = logging.LogRecord("test", logging.INFO, __file__, 1, "msg", (), None)
    for k, v in extra.items():
        setattr(r, k, v)
    return r


def test_user_context_only_id(mocker):
    f = UserContextFilter()
    r = make_record(user_id=999)

    f.filter(r)

    assert r.user_ctx == "[id=999] "


def test_user_context_only_chat_type(mocker):
    f = UserContextFilter()
    r = make_record(chat_type="group")

    f.filter(r)

    assert r.user_ctx == "[chat=group] "

def test_user_context_empty_is_empty_string(mocker):
    f = UserContextFilter()
    r = make_record()

    f.filter(r)

    assert r.user_ctx == ""

def test_user_context_non_empty_always_ends_with_space(mocker):
    f = UserContextFilter()
    r = make_record(user_id=1)
    f.filter(r)
    assert r.user_ctx.endswith(" ")

def test_user_context_user_id_zero_is_included():
    f = UserContextFilter()
    r = make_record(user_id=0)  # falsy but should be included

    f.filter(r)

    assert r.user_ctx == "[id=0] "


def test_user_context_fields_present_but_empty_strings_yields_empty():
    """
    Covers the `if not parts:` branch: fields exist but are empty/falsy,
    so no parts get appended and user_ctx should be "".
    """
    f = UserContextFilter()
    r = make_record(username="", chat_type="", user_id=None)

    f.filter(r)

    assert r.user_ctx == ""

def test_user_context_only_username():
    f = UserContextFilter()
    r = make_record(username="yusuf")

    f.filter(r)

    assert r.user_ctx == "[user=yusuf] "