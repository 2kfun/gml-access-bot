from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import messages.menu

def main_menu_kb() -> ReplyKeyboardMarkup:
    kb = [
        [KeyboardButton(text = messages.menu.ACCOUNT), KeyboardButton(text = messages.menu.PASS)],
        [KeyboardButton(text = messages.menu.LOOK_CHANGE), KeyboardButton(text = messages.menu.MODS)]
    ]
    return ReplyKeyboardMarkup(keyboard = kb, resize_keyboard = True)