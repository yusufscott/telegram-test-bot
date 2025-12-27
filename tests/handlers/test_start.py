import pytest
from telegram_test_bot.handlers.start import start_cmd


def _make_update(mocker, *, first_name="Yusuf", user_id=123, username="yusuf", chat_type="private"):
    update = mocker.Mock()

    update.effective_user = mocker.Mock()
    update.effective_user.first_name = first_name
    update.effective_user.id = user_id
    update.effective_user.username = username

    update.effective_chat = mocker.Mock()
    update.effective_chat.type = chat_type

    update.message = mocker.Mock()
    update.message.reply_text = mocker.AsyncMock()

    return update


@pytest.mark.asyncio
async def test_start_private_no_payload(mocker):
    update = _make_update(mocker, chat_type="private")
    context = mocker.Mock()
    context.args = []

    await start_cmd(update, context)

    update.message.reply_text.assert_called_once()
    text = update.message.reply_text.call_args.args[0]

    assert "Hello, Yusuf" in text
    assert "I'm the WBS Bot" in text
    assert "Start payload detected" not in text
    assert "only in private chat" not in text

    # Also assert parse_mode is set correctly
    assert update.message.reply_text.call_args.kwargs["parse_mode"] == "Markdown"


@pytest.mark.asyncio
async def test_start_private_with_payload(mocker):
    update = _make_update(mocker, chat_type="private")
    context = mocker.Mock()
    context.args = ["abc123"]

    await start_cmd(update, context)

    text = update.message.reply_text.call_args.args[0]
    assert "🔗 Start payload detected: `abc123`" in text
    assert update.message.reply_text.call_args.kwargs["parse_mode"] == "Markdown"


@pytest.mark.asyncio
async def test_start_non_private_adds_info_line(mocker):
    update = _make_update(mocker, chat_type="group")
    context = mocker.Mock()
    context.args = []

    await start_cmd(update, context)

    text = update.message.reply_text.call_args.args[0]
    assert "Some commands work only in private chat." in text
    assert update.message.reply_text.call_args.kwargs["parse_mode"] == "Markdown"
