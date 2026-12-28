from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from states.anketa import AnketaState

rt = Router()

ismlar = [
    "Ali", "Vali", "Hasan", "Husan", "Olim",
    "Aziz", "Bobur", "Jasur", "Sardor", "Akmal",
    "Bekzod", "Diyor", "Abbos", "Anvar", "Islom",
    "Muhammad", "Abdulloh", "Temur", "Javohir", "Oybek"
]


@rt.message(Command("anketa"))
async def anketa(msg: types.Message, state: FSMContext):
    await msg.answer("Ismingizni kiriting:")
    await state.set_state(AnketaState.ism)


@rt.message(AnketaState.ism)
async def ism(msg: types.Message, state: FSMContext):
    if msg.text.capitalize() not in ismlar:
        await msg.answer("Bunday ism ro'yxatda yo'q. Qaytadan kiriting:")
        return

    await state.update_data(ism=msg.text)
    await msg.answer("Familiyangizni kiriting:")
    await state.set_state(AnketaState.familya)


@rt.message(AnketaState.familya)
async def familya(msg: types.Message, state: FSMContext):
    await state.update_data(familya=msg.text)
    await msg.answer("Yoshingizni kiriting:")
    await state.set_state(AnketaState.yosh)


@rt.message(AnketaState.yosh)
async def yosh(msg: types.Message, state: FSMContext):
    if not msg.text.isdigit():
        await msg.answer("Yosh faqat raqam bo'lishi kerak!")
        return

    await state.update_data(yosh=msg.text)
    await msg.answer("Qayerdansiz?")
    await state.set_state(AnketaState.manzil)


@rt.message(AnketaState.manzil)
async def manzil(msg: types.Message, state: FSMContext):
    await state.update_data(manzil=msg.text)
    await msg.answer("Kasbingiz nima?")
    await state.set_state(AnketaState.kasb)


@rt.message(AnketaState.kasb)
async def kasb(msg: types.Message, state: FSMContext):
    await state.update_data(kasb=msg.text)
    await msg.answer("Hobbiyingiz nima?")
    await state.set_state(AnketaState.hobby)


@rt.message(AnketaState.hobby)
async def hobby(msg: types.Message, state: FSMContext):
    await state.update_data(hobby=msg.text)

    data = await state.get_data()

    await msg.answer(
        f"Anketa ma'lumotlari:\n\n"
        f"Ism: {data['ism']}\n"
        f"Familiya: {data['familya']}\n"
        f"Yosh: {data['yosh']}\n"
        f"Manzil: {data['manzil']}\n"
        f"Kasb: {data['kasb']}\n"
        f"Hobby: {data['hobby']}"
    )

    await state.clear()