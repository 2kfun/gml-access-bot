from aiogram import Bot
from config import settings

bot = Bot(settings.app.BOT_TOKEN)
    
async def notify_auth(telegram_id):
    await bot.send_message(
            chat_id = telegram_id, 
            text = f"""<b>Кто-то вошел в ваш аккаунт</b> 🤔
            
Если это были не вы - у вас есть возможность сбросить все активные сессии через соответствующую кнопку в разделе с вашим аккаунтом
            """,
            parse_mode="HTML"
        )