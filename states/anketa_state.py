from aiogram.fsm.state import State, StatesGroup

class AnketaState(StatesGroup):
    ism = State()
    familya = State()
    yosh = State()
    manzil = State()
    kasb = State()
    hobby = State()