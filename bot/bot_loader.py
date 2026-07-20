from aiogram import Bot, Dispatcher
from config import settings
import logging
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

bot = Bot(settings.bot.TOKEN, default = DefaultBotProperties(parse_mode = ParseMode.HTML))
dp = Dispatcher()
logging.basicConfig(level = logging.INFO)
