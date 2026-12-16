
from aiogram.utils.keyboard import InlineKeyboardBuilder

mashinalar = {
    "cobalt": {
        "yil": 2023,
        "km": 45000,
        "narx": 150000000,
        "rasm": "https://www.gazeta.uz/uz/2012/09/06/cobalt/"
    },

    "damas": {
        "yil": 2022,
        "km": 30000,
        "narx": 100000000,
        "rasm": "https://www.spot.uz/ru/2023/05/22/damas-labo/"
    },

    "tiko": {
        "yil": 2001,
        "km": 120000,
        "narx": 25000000,
        "rasm": "https://uz.wikipedia.org/wiki/Fayl:Tiko_avtomobilli.jpg"
    },

    "lacetti": {
        "yil": 2021,
        "km": 60000,
        "narx": 130000000,
        "rasm": "https://narxi.uz/48-chevrolet-lacetti-avtomobilining-narxi-qancha/"
    },

    "nexia 3": {
        "yil": 2020,
        "km": 75000,
        "narx": 110000000,
        "rasm": "https://www.autostrada.uz/obzor-avtomobilya-chevrolet-nexia-3/"
    },

    "onix": {
        "yil": 2024,
        "km": 15000,
        "narx": 180000000,
        "rasm": "https://www.autostrada.uz/onix-premier-sotuvi-boshlanadi/"
    },

    "tracker": {
        "yil": 2023,
        "km": 25000,
        "narx": 230000000,
        "rasm": "https://www.spot.uz/ru/2020/12/16/new-tracker/"
    },

    "malibu": {
        "yil": 2022,
        "km": 40000,
        "narx": 300000000,
        "rasm": "https://yandex.kz/images/search?text=malibu%202%20turbo"
    }
}

ranglar = [
    "qora",
    "qizil",
    "sariq",
    "oq"
]


def mashina():
    b = InlineKeyboardBuilder()

    for i in mashinalar:
        b.button(
            text=i.title(),
            callback_data=f"mashina: {i}"
        )

    b.adjust(2)

    return b.as_markup()


def rang():
    b = InlineKeyboardBuilder()

    for i in ranglar:
        b.button(
            text=i,
            callback_data=f"rang: {i}"
        )

    b.adjust(2)

    return b.as_markup()
