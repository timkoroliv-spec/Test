from aiogram.types import (
    KeyboardButtonRequestUsers,
    KeyboardButtonRequestChat
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def tugma():
    b = ReplyKeyboardBuilder()

    # User tanlash
    b.button(
        text="User",
        request_users=KeyboardButtonRequestUsers(
            request_id=439,
            user_is_bot=False,
            request_name=True,
            request_username=True,
            request_photo=True,
            max_quantity=3
        )
    )

    # Guruh tanlash
    b.button(
        text="Guruh",
        request_chat=KeyboardButtonRequestChat(
            request_id=440,
            chat_is_channel=False,
            request_title=True,
            request_username=True,
            request_photo=True
        )
    )

    # Kanal tanlash
    b.button(
        text="Kanal",
        request_chat=KeyboardButtonRequestChat(
            request_id=441,
            chat_is_channel=True,
            request_title=True,
            request_username=True,
            request_photo=True
        )
    )

    b.adjust(2, 1)

    return b.as_markup(resize_keyboard=True)