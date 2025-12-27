# Contract:
# - Always sets record.user_ctx
# - Includes trailing space when non-empty
import logging

class UserContextFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        user_id = getattr(record, "user_id", None)
        username = getattr(record, "username", None)
        chat_type = getattr(record, "chat_type", None)

        if user_id is None and username is None and chat_type is None:
            record.user_ctx = ""
            return True
        
        parts: list[str] = []

        if username:
            parts.append(f"user={username}")
        if user_id is not None:
            parts.append(f"id={user_id}")
        if chat_type:
            parts.append(f"chat={chat_type}")

        if not parts:
            record.user_ctx = ""
            return True
        
        record.user_ctx = "[" + " ".join(parts) + "] "

        return True