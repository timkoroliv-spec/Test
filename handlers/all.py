
from aiogram import Router, filters
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from states.anketa_states import AnketaState

router = Router()

ismlar = [
    "ali", "vali", "bobur", "aziz", "sardor",
    "jasur", "olim", "akmal", "anvar", "bekzod",
    "diyor", "temur", "azamat", "umar", "hasan",
    "husan", "islom", "javohir", "shohruh", "abbos"
]


@router.message(filters.Command("anketa"))
async def guruh(msg: Message, state: FSMContext):
    await state.clear()
    await msg.answer(
        "Anketangizni to'ldirish uchun savollarga javob bering!"
    )
    await msg.answer("1. Ismingiz nima?")
    await state.set_state(AnketaState.ism)


@router.message(AnketaState.ism)
async def ism_hand(msg: Message, state: FSMContext):
    if msg.text and msg.text.lower() in ismlar:
        await state.update_data(ism=msg.text)
        await msg.answer("2. Familiyangiz nima?")
        await state.set_state(AnketaState.familya)
    else:
        await msg.answer("Ismingiz ro'yxatda yo'q! Qaytadan kiriting.")


@router.message(AnketaState.familya)
async def familya_hand(msg: Message, state: FSMContext):
    await state.update_data(familya=msg.text)
    await msg.answer("3. Yoshingiz nechida?")
    await state.set_state(AnketaState.yosh)


@router.message(AnketaState.yosh)
async def yosh_hand(msg: Message, state: FSMContext):
    global yosh5
    yosh5 = msg.text
    if msg.text and msg.text.isdigit():
        await state.update_data(yosh=msg.text)
        await msg.answer("4. Qayerdansiz?")
        await state.set_state(AnketaState.manzil)
    else:
        await msg.answer("Yoshni faqat raqamda kiriting!")

@router.message(AnketaState.manzil)
async def manzil_hand(msg: Message, state: FSMContext):
    await state.update_data(manzil=msg.text)
    await msg.answer("5. Kasbingiz nima?")
    await state.set_state(AnketaState.kasb)


@router.message(AnketaState.kasb)
async def kasb_hand(msg: Message, state: FSMContext):
    await state.update_data(kasb=msg.text)
    await msg.answer("6. Hobbiyingiz nima?")
    await state.set_state(AnketaState.hobby)


@router.message(AnketaState.hobby)
async def hobby_hand(msg: Message, state: FSMContext):
    await state.update_data(hobby=msg.text)

    data = await state.get_data()
    yosh6 = int(yosh5)
    n = ""
    if yosh6 > 20:
        n += "aka sizning:\n"
    elif yosh6 < 20:
        n += "uka sizning:\n"
    else:
        n += "dosm sizning:\n"
    n += f"Ism: {data['ism']}\n"
    n += f"Familiya: {data['familya']}\n"
    n += f"Yosh: {data['yosh']}\n"
    n += f"Qayerdan: {data['manzil']}\n"
    n += f"Kasb: {data['kasb']}\n"
    n += f"Hobby: {data['hobby']}"

    await msg.answer("Barcha ma'lumotlar qabul qilindi!")
    await msg.answer(n)

    await state.clear()
