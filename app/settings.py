import os
from dataclasses import dataclass

@dataclass
class Settings:
    db_path: str
    telegram_token: str | None
    telegram_chat_id: str | None
    telegram_channel_id: str | None


def load_settings() -> Settings:
    return Settings(
        db_path=os.getenv("DB_PATH", "data/dev.db"),
        telegram_token=os.getenv("TELEGRAM_BOT_TOKEN"),
        telegram_chat_id=os.getenv("TELEGRAM_DEFAULT_CHAT_ID"), 
        telegram_channel_id=os.getenv("TELEGRAM_CHANNEL_ID"),
    )
