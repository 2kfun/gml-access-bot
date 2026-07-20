import os
from bot_loader import bot
from config import settings
from services import UserService

async def set_skin(telegram_id, file):
    user = await UserService.get_user_by_id(telegram_id)
    await bot.download(file, destination = os.path.join(settings.storage.SKIN_CAPE_PATH, "skins", f"{user.mc_name}.png"))

async def get_skin_link(telegram_id):
    user = await UserService.get_user_by_id(telegram_id)
    if os.path.exists(os.path.join(settings.storage.SKIN_CAPE_PATH, "skins", f"{user.mc_name}.png")):
        return f"{settings.storage.SKIN_CAPE_NETPATH}/skins/{user.mc_name}.png"
    else:
        raise FileNotFoundError

async def set_cape(telegram_id, file):
    user = await UserService.get_user_by_id(telegram_id)
    await bot.download(file, destination = os.path.join(settings.storage.SKIN_CAPE_PATH, "capes", f"{user.mc_name}.png"))

async def get_cape_link(telegram_id):
    user = await UserService.get_user_by_id(telegram_id)
    if os.path.exists(os.path.join(settings.storage.SKIN_CAPE_PATH, "capes", f"{user.mc_name}.png")):
        return f"{settings.storage.SKIN_CAPE_NETPATH}/capes/{user.mc_name}.png"
    else:
        raise FileNotFoundError

async def remove_skin(telegram_id):
    user = await UserService.get_user_by_id(telegram_id)
    skin_path = os.path.join(settings.storage.SKIN_CAPE_PATH, "skins", f"{user.mc_name}.png")
    if os.path.exists(skin_path):
        os.remove(skin_path)
    else:
        raise FileNotFoundError

async def remove_cape(telegram_id):
    user = await UserService.get_user_by_id(telegram_id)
    cape_path = os.path.join(settings.storage.SKIN_CAPE_PATH, "capes", f"{user.mc_name}.png")
    if os.path.exists(cape_path):
        os.remove(cape_path)
    else:
        raise FileNotFoundError