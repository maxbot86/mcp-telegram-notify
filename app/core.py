from fastmcp import FastMCP
from app.db import list_users, add_user, find_user
from app.telegram import send_telegram_message

def create_mcp() -> FastMCP:
    mcp = FastMCP("agenda-mcp")

    @mcp.tool()
    def list_users_tool() -> str:
        return list_users()

    @mcp.tool()
    def add_user_tool(name: str, phone: str = "", email: str = "") -> str:
        return add_user(name, phone, email)

    @mcp.tool()
    def find_user_tool(name: str) -> str:
        return find_user(name)

    @mcp.tool()
    def notify_telegram(message: str, chat_id: str = "") -> str:
        return send_telegram_message(message, chat_id or None)

    return mcp
