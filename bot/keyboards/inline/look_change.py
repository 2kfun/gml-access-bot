from aiogram import types
import messages.skincape_change

look_change_keyboard_choose = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = "🧥 Скин", callback_data = "look_choose:skin"),
                                                                          types.InlineKeyboardButton(text = "🏳️ Плащ", callback_data = "look_choose:cape")]
                                                        ])

look_change_keyboard_skin = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.skincape_change.OPTION_UPLOAD_SKIN, callback_data = "skin_change:upload")],
                                                                          [types.InlineKeyboardButton(text = messages.skincape_change.OPTION_DOWNLOAD_SKIN, callback_data = "skin_change:download")],
                                                                          [types.InlineKeyboardButton(text = messages.skincape_change.OPTION_REMOVE_SKIN, callback_data = "skin_change:remove")]
                                                        ])

look_change_keyboard_cape = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.skincape_change.OPTION_UPLOAD_CAPE, callback_data = "cape_change:upload")],
                                                                          [types.InlineKeyboardButton(text = messages.skincape_change.OPTION_DOWNLOAD_CAPE, callback_data = "cape_change:download")],
                                                                          [types.InlineKeyboardButton(text = messages.skincape_change.OPTION_REMOVE_CAPE, callback_data = "cape_change:remove")]
                                                        ])

look_change_keyboard_cancel = types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.skincape_change.OPTION_CANCEL, callback_data = "cancel")]])

def download_keyboard(link):
    return types.InlineKeyboardMarkup(inline_keyboard = [[types.InlineKeyboardButton(text = messages.skincape_change.LINK_DOWNLOAD, url = link)]])