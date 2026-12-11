
from aiogram import Router, filters
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from states.meva_state import MevaState
from keyboards.meva_reply import (
    name_tugma,
    kg_tugma,
    rang_tugma,
    sifat_tugma,
    dastavka_tugma,
    meva_name
)

router = Router()


@router.message(filters.Command("meva"))
async def meva_command(msg: Message, state: FSMContext):
    await state.clear()

    await msg.answer(
        "Mevalardan birini tanlang yoki nomini yozing:",
        reply_markup=name_tugma()
    )

    await state.set_state(MevaState.meva_name)


@router.message(MevaState.meva_name)
async def meva_hand(msg: Message, state: FSMContext):

    if not msg.text:
        await msg.answer("Meva nomini matn ko'rinishida kiriting!")
        return

    meva = " ".join(msg.text.lower().split())

    if meva in meva_name:
        await state.update_data(name=meva.capitalize())

        await msg.answer(
            f"{meva.capitalize()} mevasini tanladingiz.\n"
            "Necha kg kerak?",
            reply_markup=kg_tugma()
        )

        await state.set_state(MevaState.meva_kg)

    else:
        await msg.answer(
            "Bunday meva mavjud emas!\n"
            "Meva nomini qayta kiriting."
        )


@router.message(MevaState.meva_kg)
async def meva_kg_hand(msg: Message, state: FSMContext):

    kg = ["1 kg", "2 kg", "3 kg", "5 kg", "10 kg"]

    if not msg.text:
        await msg.answer("Kg miqdorini kiriting!")
        return

    if msg.text in kg:
        miqdor = int(msg.text.replace(" kg", ""))

    elif msg.text.isdigit() and int(msg.text) > 0:
        miqdor = int(msg.text)

    else:
        await msg.answer(
            "Kg miqdorini tugmadan tanlang yoki "
            "o'zingiz musbat raqam kiriting!"
        )
        return

    await state.update_data(kg=miqdor)

    await msg.answer(
        "Mevaning rangini tanlang:",
        reply_markup=rang_tugma()
    )

    await state.set_state(MevaState.meva_rang)


@router.message(MevaState.meva_rang)
async def meva_rang_hand(msg: Message, state: FSMContext):

    ranglar = ["Qizil", "Yashil", "Sariq", "Binafsha"]

    if msg.text in ranglar:
        await state.update_data(rang=msg.text)

        await msg.answer(
            "Mevaning sifatini tanlang:",
            reply_markup=sifat_tugma()
        )

        await state.set_state(MevaState.meva_sifat)

    else:
        await msg.answer("Rangni tugmalardan tanlang!")


@router.message(MevaState.meva_sifat)
async def meva_sifat_hand(msg: Message, state: FSMContext):

    sifatlar = ["Yaxshi", "O'rtacha", "A'lo"]

    if msg.text in sifatlar:
        await state.update_data(sifat=msg.text)

        await msg.answer(
            "Yetkazib berish turini tanlang:",
            reply_markup=dastavka_tugma()
        )

        await state.set_state(MevaState.dastavka)

    else:
        await msg.answer("Sifatni tugmalardan tanlang!")


@router.message(MevaState.dastavka)
async def dastavka_hand(msg: Message, state: FSMContext):

    turlar = ["Oddiy", "Tez"]

    if msg.text in turlar:
        await state.update_data(dastavka=msg.text)

        data = await state.get_data()

        await msg.answer(
            "Buyurtmangiz qabul qilindi!",
            reply_markup=ReplyKeyboardRemove()
        )

        natija = (
            "Buyurtma ma'lumotlari:\n\n"
            f"Meva: {data['name']}\n"
            f"Miqdori: {data['kg']} kg\n"
            f"Rangi: {data['rang']}\n"
            f"Sifati: {data['sifat']}\n"
            f"Yetkazib berish: {data['dastavka']}\n\n"
            "Xaridingiz uchun rahmat!"
        )

        await msg.answer(natija)

        await state.clear()

    else:
        await msg.answer(
            "Yetkazib berish turini tugmalardan tanlang!"
        )
