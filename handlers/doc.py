from aiogram import Router, types, F

from aiogram.types import (
    InlineQueryResultAudio,
    InlineQueryResultContact,
    InlineQueryResultGif,
    InlineQueryResultMpeg4Gif,
    InlineQueryResultPhoto,
    InlineQueryResultVenue,
    InlineQueryResultVoice,
    InlineQueryResultVideo,
    InlineQueryResultGame
)


router = Router()
@router.message()
async def echo(msg: types.Message):
    # print(msg.audio.file_id)
    print(msg.animation.file_id)

@router.inline_query(F.query == "audio")
async def audio(query: types.InlineQuery):
    natija = InlineQueryResultAudio(
        id="1",
        audio_url="CQACAgIAAxkBAAIC5Gsqf24MUUcH4to4oFf8muOoMI7NAAJDoAAC-AhoSTHmWLjuQINLPQQ",
        title="Ateşe Düştüm",
        performer="Mert Demir"
    )

    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "contact")
async def contact(query: types.InlineQuery):
    natija = InlineQueryResultContact(
        id="2",
        phone_number="+998901234567",
        first_name="Ali",
        last_name="Valiyev"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "gif")
async def gif(query: types.InlineQuery):
    natija = InlineQueryResultGif(
        id="3",
        gif_url="CgACAgIAAxkBAAIC52sqgRZ6aoGSKbSjuE43TQaAtRmnAAIDEwAClZdISHJVtZvSGFBIPQQ",
        thumbnail_url="CgACAgIAAxkBAAIC52sqgRZ6aoGSKbSjuE43TQaAtRmnAAIDEwAClZdISHJVtZvSGFBIPQQ",
        title="GIF animatsiya"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "mpeg4")
async def mpeg4(query: types.InlineQuery):
    natija = InlineQueryResultMpeg4Gif(
        id="4",
        mpeg4_url="CgACAgIAAxkBAAIC72sqm9ziBYhj32IeM88_e9Jf6HiMAAIoUQACheuQShcgM-d-3QsyPQQ",
        thumbnail_url="CgACAgIAAxkBAAIC72sqm9ziBYhj32IeM88_e9Jf6HiMAAIoUQACheuQShcgM-d-3QsyPQQQ",
        title="MP4 animatsiya"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "photo")
async def photo(query: types.InlineQuery):
    natija = InlineQueryResultPhoto(
        id="5",
        photo_url="https://fazo.tv/olam-uz/tabiat-va-milliylik-uyg-unlashganda-dunyo-ayollarining-an-anaviy-liboslari-foto/",
        thumbnail_url="https://fazo.tv/olam-uz/tabiat-va-milliylik-uyg-unlashganda-dunyo-ayollarining-an-anaviy-liboslari-foto/",
        title="Mening rasmim"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "venue")
async def venue(query: types.InlineQuery):
    natija = InlineQueryResultVenue(
        id="6",
        latitude=41.3111,
        longitude=69.2797,
        title="Toshkent",
        address="O'zbekiston"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "voice")
async def voice(query: types.InlineQuery):
    natija = InlineQueryResultVoice(
        id="7",
        voice_url="AwACAgQAAxkBAAIC6Wsqmccy8z0Sg1_P8NwmDdveScd2AAJBCgACUesMU2Ycd5UoQb5rPQQ",
        title="Ovozli xabar"
    )
    await query.answer([natija], cache_time=1)


@router.inline_query(F.query == "video")
async def video(query: types.InlineQuery):
    natija = InlineQueryResultVideo(
        id="8",
        video_url="https://file-examples.com/storage/fe407b7cbb6b28b86978f0e/2017/04/file_example_MP4_480_1_5MG.mp4",
        mime_type="video/mp4",
        # thumbnail_url="https://file-examples.com/storage/fe407b7cbb6b28b86978f0e/2017/04/file_example_MP4_480_1_5MG.mp4",
        thumbnail_url="https://commons.wikimedia.org/wiki/File:Yoqimtoy_mushuk.jpg",
        title="Mening videom"
    )

    @router.message(F.video)
    async def video_id(message: types.Message):
        await message.answer(
            f"Video ID:\n{message.video.file_id}"
        )
    await query.answer([natija], cache_time=1)


# @router.inline_query(F.query == "game")
# async def game(query: types.InlineQuery):
#     natija = InlineQueryResultGame(
#         id="9",
#         game_short_name="my_game"
#     )
#     await query.answer([natija], cache_time=1)
