from sqlalchemy import select
from models import Payment
from .core.session import db_conn

async def create_payment(telegram_id, label, extension_time) -> Payment:
    async with db_conn.session_factory() as session:
        payment = Payment(telegram_id = telegram_id, label = label, extension_time = extension_time)
        session.add(payment)
        await session.commit()
        await session.refresh(payment) 
        return payment
    
async def get_payment_by_label(label) -> Payment:
    async with db_conn.session_factory() as session:
        query = await session.execute(select(Payment).where(Payment.label == label))
        payment = query.scalars().first()
        return payment
    
async def update_payment(payment: Payment):
    async with db_conn.session_factory() as session:
        updated_payment = await session.merge(payment)
        await session.commit()
        await session.refresh(updated_payment)