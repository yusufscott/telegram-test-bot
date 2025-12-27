import pytest

from telegram_test_bot.handlers.start import start_cmd


@pytest.mark.asyncio
async def test_start_private_no_payload(private_update, context_empty):
    await start_cmd(private_update, context_empty)

    private_update.message.reply_text.assert_called_once()
    text = private_update.message.reply_text.call_args.args[0]

    assert "Start payload detected" not in text
    assert "only in private chat" not in text


@pytest.mark.asyncio
async def test_start_private_with_payload(private_update, context_with_payload):
    ctx = context_with_payload("abc123")

    await start_cmd(private_update, ctx)

    text = private_update.message.reply_text.call_args.args[0]
    assert "🔗 Start payload detected: `abc123`" in text


@pytest.mark.asyncio
async def test_start_group_adds_info_line(group_update, context_empty):
    await start_cmd(group_update, context_empty)

    text = group_update.message.reply_text.call_args.args[0]
    assert "Some commands work only in private chat." in text


@pytest.mark.asyncio
async def test_start_missing_user_returns_without_reply(private_update, context_empty):
    private_update.effective_user = None

    await start_cmd(private_update, context_empty)

    private_update.message.reply_text.assert_not_called()
