import sqlite3
from app.settings import load_settings
from app.logger import logger

settings = load_settings()

def get_db():
    return sqlite3.connect(settings.db_path)

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            phone TEXT,
            email TEXT,
            slack_id TEXT
        )
    """)
    conn.commit()
    conn.close()
    #logger.info("Base de datos inicializada")

def list_users() -> str:
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, phone, email, slack_id FROM users")
    rows = cur.fetchall()
    conn.close()
    #logger.info("Usuarios listados")
    return "\n".join(
        f"{id} | {name} | {phone or '-'} | {email or '-' | slack_id or '-'}"
        for id, name, phone, email, slack_id in rows
    ) or "Sin usuarios"

def add_user(name, phone, email, slack_id) -> str:
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users VALUES (NULL, ?, ?, ?, ?)",
        (name, phone, email, slack_id)
    )
    conn.commit()
    conn.close()
    #logger.info(f"Usuario {name} agregado")
    return f"Usuario {name} agregado"

def find_user(name) -> str:
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, phone, email, slack_id FROM users WHERE name LIKE ?", (f"%{name}%",))
    rows = cur.fetchall()
    conn.close()
    #logger.info(f"Usuario {name} encontrado")
    return "\n".join(
        f"{id} | {name} | {phone or '-'} | {email or '-' | slack_id or '-'}"
        for id, name, phone, email, slack_id in rows
    ) or "No encontrado"