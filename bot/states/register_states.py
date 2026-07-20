from aiogram.fsm.state import State, StatesGroup

class Register(StatesGroup):
    GET_NICKNAME = State()
    CONFIRM = State()