from aiogram import Router, types
from aiogram.fsm.context import FSMContext
import states
from aiogram import F
import messages
from utils import zoneinfo, format_access_info
import messages.menu
from services import UserService
from exceptions import UserNotFound
from config import settings
from aiogram.filters import StateFilter
import keyboards

menu = Router()

@menu.message(F.text == messages.menu.PASS)
async def pass_info(message: types.message):
    await message.delete()
    try:
        user = await UserService.get_user_by_id(message.from_user.id)
    except UserNotFound:
        await message.answer(messages.menu.REQUEST_REGISTER, parse_mode = "HTML")
        return
    
    buy_keyboard = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.menu.BUY_ACCESS.render(price = settings.app.DEFAULT_PRICE), callback_data = "buy_access")]])
    await message.answer(messages.menu.ACCESS_INFO.render(access_status = format_access_info(user)), parse_mode = "HTML", reply_markup = buy_keyboard)

@menu.message(F.text == messages.menu.ACCOUNT, StateFilter(None, states.menu.IDLE))
async def account_info(message: types.message, state: FSMContext):
    await message.delete()
    try:
        user = await UserService.get_user_by_id(message.from_user.id)
    except UserNotFound:
        await message.answer(messages.menu.CREATE_ACCOUNT, parse_mode = "HTML", reply_markup = types.ReplyKeyboardRemove())
        await state.set_state(states.register.GET_NICKNAME)
        return
    
    await message.answer(
        messages.menu.ACCOUNT_INFO.render(username = user.mc_name,
                                     reg_date = user.register_date.astimezone(zoneinfo).strftime("%d.%m.%Y, %H:%M"),
                                     access_status = format_access_info(user),
                                     is_banned = user.is_banned
                                     ),
        parse_mode = "HTML",
        reply_markup = keyboards.inline.account.logout_keyboard
    )

@menu.message(F.text == messages.menu.LOOK_CHANGE, StateFilter(None, states.menu.IDLE))
async def server_status(message: types.message):
    await message.delete()
    if not await UserService.is_user_exists(message.from_user.id):
        await message.answer(messages.menu.REQUEST_REGISTER, parse_mode = "HTML")
        return
    
    await message.answer(messages.skincape_change.LOOK_CHANGE_INTRO, parse_mode = "HTML", reply_markup = keyboards.inline.look_change.look_change_keyboard_choose)

@menu.message(F.text == messages.menu.MODS)
async def how_to_start(message: types.message):
    await message.delete()
    await message.answer(messages.menu.HOW_TO)