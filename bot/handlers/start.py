from aiogram.filters.command import Command
from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from states import menu
import messages
import keyboards

start = Router()

@start.message(Command("start"))
async def start_menu(message: types.message, state: FSMContext):
    await state.set_state(menu.IDLE)
    await message.answer(messages.menu.INTRO, reply_markup = keyboards.reply.main_menu.main_menu_kb())