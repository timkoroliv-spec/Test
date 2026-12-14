
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import (
    SwitchInlineQueryChosenChat,
    CopyTextButton,
    WebAppInfo
)


def snov_sh():
    b = InlineKeyboardBuilder()

    b.button(
        text="Tg_grux",
        url="https://t.me/py_domla"
    )

    b.button(
        text="kulgili",
        url="https://www.google.com/search?q=kulgili+videolar&rlz=1C1TJEG_enUZ1239UZ1239&oq=kul&gs_lcrp=EgZjaHJvbWUqDQgBEAAYgwEYsQMYgAQyBggAEEUYOTINCAEQABiDARixAxiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIGCAYQRRg9MgYIBxBFGDzSAQgyNjgyajBqN6gCCLACAQ&sourceid=chrome&source=chrome.ob&ie=UTF-8"
    )

    b.button(
        text="ulashish",
        switch_inline_query="kanallar"
    )

    b.button(
        text="user",
        switch_inline_query_chosen_chat=SwitchInlineQueryChosenChat(
            query="ijtimoiy tarmoqlar",
            allow_user_chats=True,
            allow_channel_chats=False
        )
    )

    b.button(
        text="nusxa olish",
        copy_text=CopyTextButton(
            text="Salom, dunyo!"
        )
    )

    b.button(
        text="card",
        copy_text=CopyTextButton(
            text="986047893208"
        )
    )

    b.button(
        text="salom",
        callback_data="salom"
    )

    b.button(
        text="Web App",
        web_app=WebAppInfo(
            url="https://www.youtube.com/"
        )
    )

    b.adjust(3)

    return b.as_markup()
