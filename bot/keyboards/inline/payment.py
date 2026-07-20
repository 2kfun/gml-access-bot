from aiogram import types
from messages import payments

def create_payment_keyboard(url, label):
    return types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = payments.PAYMENT_PAY_LINK, url = url)],
                                                                 [types.InlineKeyboardButton(text = payments.PAYMENT_CONFIRM, callback_data = f"check_payment:{str(label)}")]])