from aiogram import types, filters, Router, F
from keyboards.tugma_reply import tugma

rt = Router()


@rt.message(filters.Command("tugma"))
async def tugma2(message: types.Message):
    await message.answer(
        "Tugmalardan birini tanlang",
        reply_markup=tugma()
    )


# User
@rt.message(F.users_shared)
async def shared_hand(msg: types.Message):
    users = msg.users_shared.users

    for user in users:
        ism = user.first_name
        familya = user.last_name

        n = f"Ism: {ism if ism else 'mavjud emas'}\n"
        n += f"Familya: {familya if familya else 'mavjud emas'}\n"
        n += f"ID: {user.user_id}\n"
        n += f"You ID: {msg.from_user.id}\n"

        if user.photo:
            rasm = user.photo[-1].file_id
            await msg.answer_photo(rasm, caption=n)
        else:
            await msg.answer(n + "Rasm mavjud emas")


# Guruh va kanal
@rt.message(F.chat_shared)
async def chat_hand(msg: types.Message):
    chat = msg.chat_shared

    n = f"Chat ID: {chat.chat_id}\n"
    n += f"Sizning ID: {msg.from_user.id}\n"

    if chat.title:
        n += f"Nomi: {chat.title}\n"
    else:
        n += "Nomi: mavjud emas\n"

    if chat.username:
        n += f"Username: @{chat.username}\n"
    else:
        n += "Username: mavjud emas\n"

    if chat.photo:
        rasm = chat.photo[-1].file_id
        await msg.answer_photo(rasm, caption=n)
    else:
        await msg.answer(n + "Rasm mavjud emas")