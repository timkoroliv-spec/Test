from aiogram.utils.keyboard import InlineKeyboardBuilder

def kanal_tugma():
    btn = InlineKeyboardBuilder()

    btn.button(
        text="1-kanalga a'zo bo'lish",
        url="https://t.me/+IPZwYYFK7rM4YjZi"
    )

    btn.button(
        text="2-kanalga a'zo bo'lish",
        url="https://t.me/ekrjfjnjkelr34u9834"
    )

    btn.button(
        text="Tekshirish",
        callback_data="tekshirish"
    )

    btn.adjust(1)

    return btn.as_markup()