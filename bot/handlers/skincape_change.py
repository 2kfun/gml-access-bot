from aiogram import Router, types, F
import states
from aiogram.filters import StateFilter
from messages.payments import *
from aiogram.fsm.context import FSMContext
from services import SkinService
from keyboards.inline.look_change import *

skincape_change = Router()
        
@skincape_change.callback_query(F.data.startswith("look_choose:"), StateFilter(None, states.menu.IDLE))
async def look_change_choose(callback: types.CallbackQuery):
    chosen = callback.data.split(":")[1]
    if chosen == "skin":
        await callback.message.answer(messages.skincape_change.WHAT_YOU_WANT_SKIN, parse_mode = "HTML", reply_markup = look_change_keyboard_skin)
    elif chosen == "cape":
        await callback.message.answer(messages.skincape_change.WHAT_YOU_WANT_CAPE, parse_mode = "HTML", reply_markup = look_change_keyboard_cape)
        
    await callback.answer("")
    
@skincape_change.callback_query(F.data.startswith("skin_change:"), StateFilter(None, states.menu.IDLE))
async def skin_change(callback: types.CallbackQuery, state: FSMContext):
    chosen = callback.data.split(":")[1]
    
    if chosen == "upload":
        await state.set_state(states.lookchange.UPLOADING_SKIN)
        await callback.message.answer(messages.skincape_change.REQUEST_UPLOAD_SKIN, parse_mode = "HTML", reply_markup = look_change_keyboard_cancel)
    elif chosen == "download":
        try:
            link = await SkinService.get_skin_link(callback.from_user.id)
            await callback.message.answer(messages.skincape_change.MESSAGE_DOWNLOAD_SKIN, reply_markup = download_keyboard(link))
        except FileNotFoundError:
            await callback.message.answer(messages.skincape_change.DOWNLOAD_NO_SKIN)
    elif chosen == "remove":
        try:
            link = await SkinService.remove_skin(callback.from_user.id)
            await callback.message.answer(messages.skincape_change.SKIN_REMOVED)
        except FileNotFoundError:
            await callback.message.answer(messages.skincape_change.DOWNLOAD_NO_SKIN)
            
    await callback.answer("")
    
@skincape_change.callback_query(F.data.startswith("cape_change:"), StateFilter(None, states.menu.IDLE))
async def cape_change(callback: types.CallbackQuery, state: FSMContext):
    chosen = callback.data.split(":")[1]
    
    if chosen == "upload":
        await state.set_state(states.lookchange.UPLOADING_CAPE)
        await callback.message.answer(messages.skincape_change.REQUEST_UPLOAD_CAPE, parse_mode = "HTML", reply_markup = look_change_keyboard_cancel)
    elif chosen == "download":
        try:
            link = await SkinService.get_cape_link(callback.from_user.id)
            await callback.message.answer(messages.skincape_change.MESSAGE_DOWNLOAD_CAPE, reply_markup = download_keyboard(link))
        except FileNotFoundError:
            await callback.message.answer(messages.skincape_change.DOWNLOAD_NO_CAPE)
    elif chosen == "remove":
        try:
            link = await SkinService.remove_cape(callback.from_user.id)
            await callback.message.answer(messages.skincape_change.CAPE_REMOVED)
        except FileNotFoundError:
            await callback.message.answer(messages.skincape_change.DOWNLOAD_NO_CAPE)
              
    await callback.answer("")
    
@skincape_change.message(F.document, F.document.mime_type == "image/png", StateFilter(states.lookchange.UPLOADING_SKIN))
async def upload_skin(message: types.message, state: FSMContext):
    await SkinService.set_skin(message.from_user.id, message.document)
    await message.answer(messages.skincape_change.UPLOADED_SKIN)
    await state.set_state(states.menu.IDLE)
    
@skincape_change.message(F.document, F.document.mime_type == "image/png", StateFilter(states.lookchange.UPLOADING_CAPE))
async def upload_cape(message: types.message, state: FSMContext):
    await SkinService.set_cape(message.from_user.id, message.document)
    await message.answer(messages.skincape_change.UPLOADED_CAPE)
    await state.set_state(states.menu.IDLE)

@skincape_change.message(StateFilter(states.lookchange.UPLOADING_CAPE, states.lookchange.UPLOADING_SKIN))
async def upload_dont_understand(message: types.message):
    await message.answer(messages.skincape_change.INVALID_FORMAT)
    
@skincape_change.callback_query(F.data.startswith("cancel"), StateFilter(states.lookchange.UPLOADING_CAPE, states.lookchange.UPLOADING_SKIN))
async def cape_change(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer(messages.skincape_change.CANCEL)
    await state.set_state(states.menu.IDLE)
    await callback.answer("")
    
