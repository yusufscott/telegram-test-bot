import logging

from telegram import Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def echo_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message is None or update.message.text is None:
        logger.debug("Echo ignored: no message/text")
        return

    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=update.message.text,
    )
