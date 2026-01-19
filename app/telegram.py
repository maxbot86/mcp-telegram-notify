import requests
from app.settings import load_settings

settings = load_settings()

def send_telegram_message(message: str, chat_id: str | None = None) -> str:
    """
    chat_id:
      - Usuario: 123456789
      - Grupo: -987654321
      - Canal: @mi_canal
    """
    if not settings.telegram_token:
        return "❌ Telegram no configurado"

    target_chat = chat_id or settings.telegram_chat_id
    if not target_chat:
        return "❌ chat_id no definido"

    url = f"https://api.telegram.org/bot{settings.telegram_token}/sendMessage"

    payload = {
        "chat_id": target_chat,
        "text": message,
        "parse_mode": "Markdown"
    }

    r = requests.post(url, json=payload, timeout=10)
    return "✅ Mensaje enviado" if r.ok else f"❌ Error Telegram {r.text}"
