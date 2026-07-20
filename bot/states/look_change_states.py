from aiogram.fsm.state import State, StatesGroup

class LookChange(StatesGroup):
    UPLOADING_SKIN = State()
    UPLOADING_CAPE = State()