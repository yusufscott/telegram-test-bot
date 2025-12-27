import logging

from telegram import Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def echo_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    message = update.message

    if chat is None or message is None or message.text is None:
        logger.debug("Echo ignored: no message/text")
        return

    await context.bot.send_message(
        chat_id=chat.id,
        text=message.text,
    )
