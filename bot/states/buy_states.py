from aiogram.fsm.state import State, StatesGroup

class Buy(StatesGroup):
    GET_ACCESS_PERIOD = State()