# Telegram Bot + Auth API for Minecraft server

A microservice system for managing accounts, selling passes, and controlling access to a Minecraft server via a Telegram bot. Designed for use with the GML launcher backend.

---

## Architecture

The system consists of three main services:
- Telegram bot
- REST API server for authorization and active session verification
- Minecraft Forge mod

The GML backend uses the REST API for authorization to verify login credentials. The Minecraft mod uses the API to verify an active session on the server

```mermaid
flowchart LR
    Launcher["GML Launcher\n(Minecraft launcher)"]
    GML["GML Backend"]

    API["REST API"]
    Bot["Telegram Bot"]

    Server["Minecraft Server"]

    DB[("PostgreSQL")]

    Launcher --> GML
    GML --> API 

    Server --> API

    API --> DB
    Bot --> DB
    Bot --> GML

    classDef own fill:#d8f5d0,stroke:#2d6a4f,color:#000;
    class API,Bot,Server own;
```

---

## Technology stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.14 |
| Telegram Bot | Aiogram |
| REST API | FastAPI |
| ASGI Server | Uvicorn |
| ORM | SQLAlchemy (asyncpg) |
| Database | PostgreSQL 17 |
| Payments | YooMoney |
| Templates | Jinja2 |
| Testing | pytest |
| Containerization | Docker Compose |

---

## Quick start

### 1. Clone a repository

```bash
git clone https://github.com/2kfun/gml-access-bot.git
```

### 2. Set up environment

Copy `.env.example` to `.env` and fill in the variables:

```bash
cp .env.example .env
```

### 3. Run with Docker Compose

```bash
docker compose up -d --build
```

---

## Features

### Telegram Bot

- User registration
- Payment for access
- Generation of temporary login passwords
- Session management - the ability to log out of an account on all devices if it is compromised
- Customizing the appearance on a Minecraft server

### API

#### `POST /api/v1/auth`

Log in via the launcher.

#### `GET /api/v1/access`

Access verification (for the game server).