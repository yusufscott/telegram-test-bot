import logging

import pytest

from telegram_test_bot.config import Settings


# --- Logging fixtures ---
@pytest.fixture
def make_log_record():
    """
    Factory fixture for creating LogRecord objects with optional extra attributes.
    NOTE: Avoids passing dict args into LogRecord(...) on Python 3.14 (can KeyError).
    """

    def _make(msg="msg", *, args=(), name="test", level=logging.INFO, **extra):
        constructor_args = args if isinstance(args, tuple) else ()

        record = logging.LogRecord(
            name=name,
            level=level,
            pathname=__file__,
            lineno=1,
            msg=msg,
            args=constructor_args,
            exc_info=None,
        )

        # If caller provided dict/scalar args, attach after construction
        if args and not isinstance(args, tuple):
            record.args = args

        for k, v in extra.items():
            setattr(record, k, v)
        return record

    return _make


# --- Telegram factory fixtures ---
@pytest.fixture
def make_context(mocker):
    """
    Factory fixture for a PTB-ish context mock.
    Provides:
      - context.args (list)
      - context.bot.send_message (AsyncMock)
    Usage:
        ctx = make_context(args=["payload"])
    """

    def _make(*, args=None):
        ctx = mocker.Mock()
        ctx.args = list(args) if args is not None else []
        ctx.bot = mocker.Mock()
        ctx.bot.send_message = mocker.AsyncMock()
        return ctx

    return _make


@pytest.fixture
def make_update(mocker):
    """
    Factory fixture for a PTB-ish update mock.
    Provides:
      - update.effective_user.first_name / id / username
      - update.effective_chat.id / type
      - update.message.text
      - update.message.reply_text (AsyncMock)
    Usage:
        upd = make_update(chat_type="group", text="hi")
    """

    def _make(
        *,
        first_name="Yusuf",
        user_id=123,
        username="yusuf",
        chat_id=42,
        chat_type="private",
        text="hello world",
        with_message=True,
    ):
        update = mocker.Mock()

        update.effective_user = mocker.Mock()
        update.effective_user.first_name = first_name
        update.effective_user.id = user_id
        update.effective_user.username = username

        update.effective_chat = mocker.Mock()
        update.effective_chat.id = chat_id
        update.effective_chat.type = chat_type

        if with_message:
            update.message = mocker.Mock()
            update.message.text = text
            update.message.reply_text = mocker.AsyncMock()
        else:
            update.message = None

        return update

    return _make


# --- Settings fixtures ---
@pytest.fixture
def token_env(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC_DEF")
    return "123:ABC_DEF"


@pytest.fixture
def settings(token_env):
    return Settings()


# --- Semantic Telegram fixtures (thin wrappers around make_update/make_context) ---
@pytest.fixture
def private_update(make_update):
    """Default private chat Update."""
    return make_update(chat_type="private")


@pytest.fixture
def group_update(make_update):
    """Default group chat Update."""
    return make_update(chat_type="group")


@pytest.fixture
def private_update_no_message(make_update):
    """Private chat Update with no message object."""
    return make_update(chat_type="private", with_message=False)


@pytest.fixture
def context_empty(make_context):
    """Context with no args."""
    return make_context()


@pytest.fixture
def context_with_payload(make_context):
    """Factory for Context with a single payload arg."""

    def _make(payload="abc123"):
        return make_context(args=[payload])

    return _make


# --- Token/URL fixtures ---
@pytest.fixture
def token_url():
    """Reusable token + URLs for redaction tests."""
    token = "123:ABC_defGHI"
    return {
        "token": token,
        "bot_url": f"https://api.telegram.org/bot{token}/getMe",
        "file_url": f"https://api.telegram.org/file/bot{token}/photos/1.jpg",
        "file_url_upper": f"HTTPS://API.TELEGRAM.ORG/FILE/BOT{token}/photos/1.jpg",
    }
