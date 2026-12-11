
from aiogram.utils.keyboard import ReplyKeyboardBuilder

meva_name = [
    "olma", "banan", "uzum", "anor", "nok",
    "shaftoli", "o'rik", "gilos", "olcha",
    "qulupnay", "tarvuz", "qovun", "mango",
    "ananas", "apelsin", "mandarin", "limon",
    "behi", "olxo'ri", "anjir"
]


def name_tugma():
    b = ReplyKeyboardBuilder()
    for meva in meva_name:
        b.button(text=meva.capitalize())
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)


def kg_tugma():
    b = ReplyKeyboardBuilder()
    for kg in ["1 kg", "2 kg", "3 kg", "5 kg", "10 kg"]:
        b.button(text=kg)
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)


def rang_tugma():
    b = ReplyKeyboardBuilder()
    for rang in ["Qizil", "Yashil", "Sariq", "Binafsha"]:
        b.button(text=rang)
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def sifat_tugma():
    b = ReplyKeyboardBuilder()
    for sifat in ["Yaxshi", "O'rtacha", "A'lo"]:
        b.button(text=sifat)
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def dastavka_tugma():
    b = ReplyKeyboardBuilder()
    for tur in ["Oddiy", "Tez"]:
        b.button(text=tur)
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)
