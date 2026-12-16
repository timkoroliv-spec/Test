
from aiogram import Router, filters, F, types

from keyboards.car_inline import (
    mashina,
    rang,
    mashinalar
)

router = Router()

car = {}


@router.message(filters.Command("mashina"))
async def a(msg: types.Message):
    await msg.answer(
        "🚘 Mashina tanlang:",
        reply_markup=mashina()
    )


@router.callback_query(F.data.startswith("mashina:"))
async def mashina2(callback: types.CallbackQuery):

    tanlov = callback.data.split(": ")[1]

    car[callback.from_user.id] = tanlov

    await callback.answer()

    await callback.message.edit_text(
        f"{tanlov.title()} uchun rang tanlang:",
        reply_markup=rang()
    )


@router.callback_query(F.data.startswith("rang:"))
async def rang2(callback: types.CallbackQuery):
    tanlangan_rang = callback.data.split(": ", 1)[1]

    tanlangan_mashina = car.get(callback.from_user.id)

    if tanlangan_mashina is None:
        await callback.answer(
            "Avval mashina tanlang!",
            show_alert=True
        )
        return

    malumot = mashinalar[tanlangan_mashina]

    matn = f"""
🚘 Mashina: {tanlangan_mashina.title()}

🎨 Rang: {tanlangan_rang}
📅 Yili: {malumot['yil']}
🛣 Yurgan masofasi: {malumot['km']:,} km
💰 Narxi: {malumot['narx']:,} so'm
"""

    await callback.answer("Mashina tanlandi!")

    await callback.message.delete()

    await callback.message.answer_photo(
        photo=malumot["rasm"],
        caption=matn
    )

    del car[callback.from_user.id]
