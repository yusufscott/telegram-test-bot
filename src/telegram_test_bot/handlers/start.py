import logging

from telegram import Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    message = update.message

    if user is None or chat is None or message is None:
        return

    payload = context.args[0] if context.args else None

    logger.info(
        "Start command used",
        extra={
            "user_id": user.id,
            "username": user.username,
            "chat_type": chat.type,
        },
    )

    lines = [
        f"Hello, {user.first_name}",
        "",
        "I'm the WBS Bot",
        "Here's what I can do:",
        "• /help - show available commands",
        "• /info <username> - get user info",
    ]

    if payload:
        lines.append("")
        lines.append(f"🔗 Start payload detected: `{payload}`")

    if chat.type != "private":
        lines.append("")
        lines.append("ℹ️ Some commands work only in private chat.")

    await message.reply_text(
        "\n".join(lines),
        parse_mode="Markdown",
    )
