import pytest

from telegram_test_bot.handlers.echo import echo_msg


@pytest.mark.asyncio
async def test_echo_sends_message_to_same_chat(private_update, context_empty):
    await echo_msg(private_update, context_empty)

    context_empty.bot.send_message.assert_called_once_with(
        chat_id=private_update.effective_chat.id,
        text=private_update.message.text,
    )


@pytest.mark.asyncio
async def test_echo_with_no_message_does_not_crash(private_update_no_message, context_empty):
    await echo_msg(private_update_no_message, context_empty)
    context_empty.bot.send_message.assert_not_called()
