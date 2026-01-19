from app.core import create_mcp
from app.db import init_db
from fastapi import FastAPI



init_db()
mcp = create_mcp()
app = FastAPI()
mcp.mount(app)

#    mcp.run(transport="http", host="127.0.0.1", port=8000, path="/mcp")
#    mcp.run(transport="http",host="0.0.0.0", port=3333)
