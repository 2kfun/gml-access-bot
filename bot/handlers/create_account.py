from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from aiogram import F
import states
from utils import validate_username
from aiogram.filters import StateFilter
from services import UserService
from exceptions import UserAlreadyExists
import messages.register
import keyboards

create_account = Router()

@create_account.message(states.register.GET_NICKNAME)
async def get_username(message: types.message, state: FSMContext):
    try:
        validate_username(message.text)
        await state.set_state(states.register.CONFIRM)
        await message.answer(messages.register.CONFIRM_INPUT.render(username = message.text), parse_mode = "HTML", reply_markup = keyboards.inline.register.confirm_keyboard(message.text))
        
    except ValueError as e:
        await message.answer(e.args[0])
        return
    
@create_account.callback_query(F.data.startswith("username"), StateFilter(states.register.CONFIRM))
async def confirm_username(callback: types.CallbackQuery, state: FSMContext):
    answer = callback.data.split(":")
    
    if answer[1] == "accept":
        try:
            await UserService.create_user(callback.from_user.id, answer[2])
            await state.set_state(states.menu.IDLE)
            await callback.message.answer(messages.register.ACCOUNT_CREATED, reply_markup = keyboards.reply.main_menu.main_menu_kb())
            await callback.answer("")
            return
        
        except UserAlreadyExists:
            await callback.message.answer(messages.register.USER_EXISTS)
            await state.set_state(states.register.GET_USERNAME)
            await callback.answer("")
    
    await callback.message.answer(messages.register.TRY_AGAIN)
    await state.set_state(states.register.GET_USERNAME)
    await callback.answer("")