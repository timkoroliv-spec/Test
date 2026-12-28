from aiogram import types, Router, F
from keyboards.azolik import kanal_tugma

rt = Router()

azo = [
    "-1005951781331",
    "-1002880169080",
]


@rt.message(F.text == "/start")
async def start_hand(msg: types.Message):

    for i in azo:
        user = await msg.bot.get_chat_member(
            chat_id=i,
            user_id=msg.from_user.id
        )

        if user.status not in ["creator", "administrator", "member"]:
            await msg.answer(
                "Barcha kanallarga a'zo bo'ling!",
                reply_markup=kanal_tugma()
            )
            return

    await msg.answer(
        "Barcha kanallarga a'zosiz! Marhamat, foydalaning."
    )


@rt.callback_query(F.data == "tekshirish")
async def tekshir(callback: types.CallbackQuery):

    for i in azo:
        user = await callback.bot.get_chat_member(
            chat_id=i,
            user_id=callback.from_user.id
        )

        if user.status not in ["creator", "administrator", "member"]:
            await callback.answer(
                "Siz hali barcha kanallarga a'zo bo'lmagansiz!",
                show_alert=True
            )
            return

    await callback.message.edit_text(
        "Barcha kanallarga a'zosiz! Marhamat, foydalaning."
    )

    await callback.answer()