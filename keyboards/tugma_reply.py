
from aiogram.types import (
    WebAppInfo,
    KeyboardButtonRequestUsers,
    KeyboardButtonRequestChat
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def tugma():
    b = ReplyKeyboardBuilder()

    b.button(text="oddiy text")

    b.button(
        text="telefon",
        request_contact=True
    )

    b.button(
        text="lakatsiya",
        request_location=True
    )

    b.button(
        text="instagram",
        web_app=WebAppInfo(
            url="https://www.instagram.com"
        )
    )
    b.button(
        text="youtube",
        web_app=WebAppInfo(
            url="https://www.youtube.com"
        )
    )

    b.button(
        text="user",
        request_users=KeyboardButtonRequestUsers(
            request_id=439,
            user_is_bot=False,
            user_is_premium=True,
            max_quantity=5
        )
    )

    b.button(
        text="kanal",
        request_chat=KeyboardButtonRequestChat(
            request_id=440,
            chat_is_channel=True,
            chat_is_forum=False,
            chat_has_username=True,
            chat_is_created=False,
            bot_is_member=False,
        )
    )

    b.adjust(3)

    return b.as_markup(resize_keyboard=True)
