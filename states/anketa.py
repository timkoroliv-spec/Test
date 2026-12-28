from aiogram.fsm.state import StatesGroup, State

class AnketaState(StatesGroup):
    ism = State()
    familya = State()
    yosh = State()
    manzil = State()
    kasb = State()
    hobby = State()