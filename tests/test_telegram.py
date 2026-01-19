from app.telegram import send_telegram_message
from app.settings import load_settings

settings = load_settings()

def test_telegram_mock(monkeypatch):

    def fake_post(*args, **kwargs):
        class R:
            ok = True
        return R()

    monkeypatch.setattr("requests.post", fake_post)

    assert send_telegram_message("hola") == "Mensaje enviado"
