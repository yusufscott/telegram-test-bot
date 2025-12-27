import pytest
from telegram_test_bot.handlers.echo import echo_msg


@pytest.mark.asyncio
async def test_echo_sends_message_to_same_chat(mocker):
    update = mocker.Mock()
    context = mocker.Mock()

    update.effective_chat = mocker.Mock()
    update.effective_chat.id = 42

    update.message = mocker.Mock()
    update.message.text = "hello world"

    context.bot = mocker.Mock()
    context.bot.send_message = mocker.AsyncMock()

    await echo_msg(update, context)

    context.bot.send_message.assert_called_once_with(chat_id=42, text="hello world")

@pytest.mark.asyncio
async def test_echo_with_no_message_does_not_crash(mocker):
    update = mocker.Mock()
    context = mocker.Mock()

    update.message = None
    context.bot = mocker.Mock()
    context.bot.send_message = mocker.AsyncMock()

    await echo_msg(update, context)

    context.bot.send_message.assert_not_called()
