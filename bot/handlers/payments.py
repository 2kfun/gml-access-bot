from aiogram import Router, types, F
import states
from services import PaymentService
from aiogram.filters import StateFilter
import messages.payments
from messages.payments import *
import keyboards

payments = Router()

@payments.callback_query(F.data == "buy_access", StateFilter(None, states.menu.IDLE))
async def buy_access(callback: types.CallbackQuery):
    payment = await PaymentService.create_payment(callback.from_user.id)
    await callback.message.answer(messages.payments.PAYMENT_INTRO, parse_mode = "HTML", reply_markup = keyboards.inline.payment.create_payment_keyboard(payment["payment_url"], payment["payment_label"]))
    await callback.answer("")
        
@payments.callback_query(F.data.startswith("check_payment:"), StateFilter(None, states.menu.IDLE))
async def check_payment(callback: types.CallbackQuery):
    payment_label = callback.data.split(":")[1]
    
    if await PaymentService.get_payment_status(payment_label):
        await callback.message.answer(PAYMENT_ALREADY_DONE)
    else:
        if await PaymentService.check_payment(payment_label):
            await PaymentService.process_payment(payment_label)
            await callback.message.answer(PAYMENT_SUCCESS)
        else:
            await callback.message.answer(PAYMENT_ERROR)
    await callback.answer("")