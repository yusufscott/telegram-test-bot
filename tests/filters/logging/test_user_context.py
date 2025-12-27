import logging
from telegram_test_bot.filters.logging.user_context import UserContextFilter


def make_record(**extra):
    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="hello",
        args=(),
        exc_info=None,
    )
    for k, v in extra.items():
        setattr(record, k, v)
    return record


def test_user_context_empty_when_no_fields():
    filt = UserContextFilter()
    record = make_record()

    filt.filter(record)

    assert record.user_ctx == ""


def test_user_context_formats_all_fields():
    filt = UserContextFilter()
    record = make_record(
        user_id=123,
        username="yusuf",
        chat_type="private",
    )

    filt.filter(record)

    assert record.user_ctx == "[user=yusuf id=123 chat=private] "
