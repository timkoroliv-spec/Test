from aiogram import types, filters, Router
from keyboards.tugma_reply import tugma
rt = Router()
@rt.message(filters.Command("tugma", prefix="/f7r"))
async def tugma2(message: types.Message):
    await message.answer("tugmalardan birirni tnag", reply_markup=tugma())


