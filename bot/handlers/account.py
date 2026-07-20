from aiogram import Router, types, F
import states
from aiogram.filters import StateFilter
import messages.account
from messages.payments import *
import keyboards
import httpx
import logging
from config import settings
from services import UserService, AuthService

account = Router()

@account.callback_query(F.data == "generate_pass", StateFilter(None, states.menu.IDLE))
async def generate_pass(callback: types.CallbackQuery):
    temp_pass = await AuthService.generate_2fa(callback.from_user.id)
    await callback.message.answer(messages.account.TEMPASS.render(password = temp_pass))
    await callback.answer("")

@account.callback_query(F.data == "logout", StateFilter(None, states.menu.IDLE))
async def logout(callback: types.CallbackQuery):
    await callback.message.answer(messages.account.LOGOUT_CONFIRM, parse_mode = "HTML", reply_markup = keyboards.inline.account.logout_keyboard_confirm)
    await callback.answer("")
    
@account.callback_query(F.data.startswith("logout:"), StateFilter(None, states.menu.IDLE))
async def logout_confirm(callback: types.CallbackQuery):
    choice = callback.data.split(":")[1]
    if choice == "yes":
        
        user = await UserService.get_user_by_id(callback.from_user.id)
        headers = {
            "Authorization": f"Bearer {settings.gml.APP_TOKEN}",
            "Content-Type": "application/json"
        }
        
        async with httpx.AsyncClient() as client:
            try:
                await client.post(url = settings.gml.API_URL + "/players/remove", json = [user.uuid],headers=headers)
                await callback.message.answer(messages.account.LOGOUT_SUCCESS, parse_mode = "HTML")
            except Exception as e:
                logging.error(e)
                await callback.message.answer(messages.account.LOGOUT_FAILED, parse_mode = "HTML")
            
    elif choice == "no":
        pass
    await callback.message.delete()
    await callback.answer("")