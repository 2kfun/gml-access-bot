import pytest
from database.core import db_conn
from sqlalchemy import text
from services import UserService

@pytest.fixture(autouse=True)
async def clean_db():
    await db_conn.init_models()
    yield
    async with db_conn.engine.begin() as conn:
        await conn.execute(text('TRUNCATE "Users", "Payments", "auth_codes" CASCADE'))
    await db_conn.engine.dispose()

@pytest.fixture
async def existing_user():
    tg_id = 1234567890
    await UserService.create_user(tg_id, "Notch")
    return tg_id
