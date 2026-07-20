from sqlalchemy import select, desc
from models import AuthCode
from .core.session import db_conn
from datetime import datetime, timezone

async def create_auth_code(telegram_id, code, expire_date) -> AuthCode:
    async with db_conn.session_factory() as session:
        authCode = AuthCode(telegram_id = telegram_id, code = code, expires_at = expire_date)
        session.add(authCode)
        await session.commit()
        await session.refresh(authCode) 
        return authCode
    
async def get_active_auth_code(telegram_id) -> AuthCode:
    async with db_conn.session_factory() as session:
        query = await session.execute(
            select(AuthCode)
            .where(
                AuthCode.telegram_id == telegram_id,
                AuthCode.is_used == False,
                AuthCode.expires_at > datetime.now(timezone.utc)
            )
            .order_by(desc(AuthCode.expires_at))
            .limit(1)
        )
        authCode = query.scalars().first()
        return authCode
    
async def update_code(code: AuthCode):
    async with db_conn.session_factory() as session:
        updated_code = await session.merge(code)
        await session.commit()
        await session.refresh(updated_code)