from sqlalchemy import select
from models import User
from .core.session import db_conn

async def create_user(telegram_id, mc_name):
    async with db_conn.session_factory() as session:
        user = User(telegram_id = telegram_id, mc_name = mc_name)
        session.add(user)
        await session.commit()
        await session.refresh(user) 
        return user
    
async def get_user_by_id(telegram_id) -> User:
    async with db_conn.session_factory() as session:
        query = await session.execute(select(User).where(User.telegram_id == telegram_id))
        user = query.scalars().first()
        return user
    
async def get_user_by_uuid(uuid) -> User:
    async with db_conn.session_factory() as session:
        query = await session.execute(select(User).where(User.uuid == uuid))
        user = query.scalars().first()
        return user
    
async def get_user_by_mcname(username) -> User:
    async with db_conn.session_factory() as session:
        query = await session.execute(select(User).where(User.mc_name == username))
        user = query.scalars().first()
        return user
    
async def update_user(user: User):
    async with db_conn.session_factory() as session:
        session.add(user)
        await session.commit()
        await session.refresh(user)