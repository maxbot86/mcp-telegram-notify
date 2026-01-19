
# MCP Agenda – FastMCP + SQLite + Telegram

Este proyecto implementa un **MCP (Model Context Protocol) Server** utilizando **FastMCP**, con una base de datos **SQLite** tipo agenda de usuarios y tools para interacción externa (por ejemplo, envío de mensajes a Telegram).


## 🎯 ¿Qué problema resuelve este proyecto?

Este MCP permite exponer información estructurada (agenda de usuarios)
y acciones externas (mensajería) a modelos LLM mediante el protocolo MCP,
de forma local (Claude Desktop) o remota (HTTP).

## ❌ Qué NO es este proyecto

- No es un chatbot
- No es un backend tradicional
- No es un plugin de Claude

Es un **MCP Server** reutilizable por cualquier cliente compatible.


## 🧩 Ejemplo de Tools disponibles

- `add_contact(name, phone)`
- `list_contacts()`
- `notify_group(message)`


El servidor puede ejecutarse en **modo dual**:
- 🖥️ **STDIO** → para uso con **Claude Desktop**
- 🌐 **HTTP (FastAPI + SSE)** → para uso como servicio

---

## 🧠 Arquitectura General

- **FastMCP** como motor MCP
- **SQLite** como almacenamiento local
- **Python 3.10+**
- **Poetry** para gestión de dependencias
- **FastAPI** para exposición HTTP
- **Telegram Bot API** para mensajería

```
mcp-agenda/
├── app/
│   ├── db.py
│   ├── models.py
│   ├── tools.py
│   └── telegram.py
├── server_stdio.py
├── server_http.py
├── tests/
├── pyproject.toml
├── poetry.lock
└── README.md
```

---

## 🚀 Instalación

### 1️⃣ Clonar repositorio

```bash
git clone https://github.com/tu-org/mcp-agenda.git
cd mcp-agenda
```

### 2️⃣ Instalar dependencias

```bash
poetry install
```

---

## 🖥️ Uso con Claude Desktop (STDIO)

Claude Desktop se comunica con MCP **exclusivamente por STDIO**.

### ▶️ Ejecutar el servidor

```bash
poetry run python server_stdio.py
```

⚠️ Importante:
- **STDOUT debe estar 100% limpio**
- No usar `print()`
- Logs siempre a `stderr`

---

## 📄 Configuración MCP en Claude Desktop

Editar el archivo de configuración de Claude (ejemplo `mcp.json`):

```json
{
  "mcpServers": {
    "agenda-mcp": {
      "command": "poetry",
      "args": ["run", "python", "server_stdio.py"],
      "cwd": "/ruta/absoluta/al/proyecto/mcp-agenda",
      "env": {
        "DB_PATH": "/ruta/absoluta/al/proyecto/mcp-agenda/data/users.db",
        "TELEGRAM_BOT_TOKEN": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "TELEGRAM_DEFAULT_CHAT_ID": "1111111111111111",
        "TELEGRAM_CHANNEL_ID": "@mcp_max_test"
      }
    }
  }
}

```

Reiniciar Claude Desktop luego de guardar.

---

## 🌐 Uso en modo HTTP (FastAPI)

Este modo permite exponer el MCP como servicio HTTP (por ejemplo para testing, integraciones o producción).

### ▶️ Ejecutar servidor HTTP

```bash
poetry run uvicorn server_http:app --host 0.0.0.0 --port 3333
```

Endpoints disponibles:
- `/mcp` → endpoint MCP (SSE)
- `/health` → healthcheck

⚠️ Nota:
- **Claude Desktop NO usa este modo**
- HTTP es solo un wrapper, el protocolo MCP sigue siendo SSE/JSON-RPC

---

## 🧪 Testing

```bash
poetry run pytest
```

Poetry se encarga de:
- PYTHONPATH correcto
- entorno virtual
- dependencias

---

## 📦 Versionado

Se utiliza **Versionado Semántico**:

```
MAJOR.MINOR.PATCH
```

Ejemplo:
```bash
poetry version minor
```

---


## 🤖 Telegram Tool

El proyecto incluye una tool MCP para enviar mensajes a **grupos de Telegram** usando un Bot.

Requisitos:
- Token del bot
- Chat ID del grupo

Configuración vía variables de entorno:

```bash
export TELEGRAM_BOT_TOKEN=xxxx
export TELEGRAM_CHAT_ID=-123456789
```

---

## ✨ Autor

Maximiliano Mansilla  
Proyecto educativo / experimental MCP

![Python](https://img.shields.io/badge/python-3.10+-blue)
![Poetry](https://img.shields.io/badge/poetry-enabled-brightgreen)
![MCP](https://img.shields.io/badge/MCP-compatible-purple)