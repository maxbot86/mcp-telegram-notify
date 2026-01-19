from app.core import create_mcp
from app.db import init_db

if __name__ == "__main__":
    init_db()
    mcp = create_mcp()
    mcp.run()  # 👈 STDIO