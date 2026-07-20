from aiogram import types
import messages.account

logout_keyboard = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.account.OPTION_GENPASS, callback_data = "generate_pass")],
                                                                [types.InlineKeyboardButton(text = messages.account.OPTION_LOGOUT, callback_data = "logout")]])
logout_keyboard_confirm = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.account.LOGOUT_YES, callback_data = "logout:yes")],
                                                                        [types.InlineKeyboardButton(text = messages.account.LOGOUT_NO, callback_data = "logout:no")]])