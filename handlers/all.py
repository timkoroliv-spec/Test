from aiogram import Router, filters
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
from keyboards.tugma_inline import snov_sh

router = Router()
@router.message(filters.Command("shtugma"))
async def guruh(msg: Message, state: FSMContext):
    await msg.answer("shaffof tugmalardan tanlang", reply_markup=snov_sh())

@router.callback_query()
async def callback(callback: CallbackQuery, state: FSMContext):
    await callback.answer(
        text="Javohir uddaladi: şaxmat toji endi Özbekistonda! “Elektromobilga  hayotiga oid asosiy mavzulari – Kun.uz dayjestida.",
        show_alert=True,
        cache_time=1,
    )
