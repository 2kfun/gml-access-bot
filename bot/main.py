import asyncio
from database.core import db_conn
from bot_loader import dp, bot
import handlers

async def main():
    await db_conn.init_models()
    await bot.delete_webhook(drop_pending_updates = True)
    dp.include_routers(handlers.create_account, handlers.menu, handlers.start, handlers.payments, handlers.skincape_change, handlers.account)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())