from aiogram import types
from messages import register

def confirm_keyboard(username):
    return types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = register.BUTTON_YES, callback_data = f"username:accept:{username}"),
                                                          types.InlineKeyboardButton(text = register.BUTTON_NO, callback_data = f"username:deny")
                                                        ]])