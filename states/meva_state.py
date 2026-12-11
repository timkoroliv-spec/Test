
from aiogram.fsm.state import StatesGroup, State

class MevaState(StatesGroup):
    meva_name = State()
    meva_kg = State()
    meva_rang = State()
    meva_sifat = State()
    dastavka = State()
