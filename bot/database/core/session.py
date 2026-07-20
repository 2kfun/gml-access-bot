from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from models import Base
from config import settings
from aiogram import loggers

DATABASE_URL = f"postgresql+asyncpg://{settings.db.USER}:{settings.db.PASSWORD}@{settings.db.ADDRESS}/{settings.db.NAME}"

class Database:
    def __init__(self):
        self.engine = create_async_engine(
            DATABASE_URL, 
            pool_size=10, 
            max_overflow=20,
        )
        
        self.session_factory = async_sessionmaker(
            bind=self.engine, 
            class_=AsyncSession, 
            expire_on_commit=False
        )

    async def init_models(self):
        loggers.event.info("Creating models...")
        async with self.engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)
        loggers.event.info("Models created")

db_conn = Database()