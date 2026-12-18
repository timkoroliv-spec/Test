from aiogram import types, Router, F
v = [
    "AwACAgIAAxkBAAJFrGsiLUuPMgQlyrG7B3g8lXhf-uhOAAJBowAC6FMQSWvfP3Y3azt_PQQ",
    "AwACAgIAAxkBAAJFrWsiLWTfnx8MMJ2-_ENxiBymjKgOAAJDowAC6FMQSel9iQ794npQPQQ"
]
rt = Router()
# @rt.message()
# async def s(msg: types.Message):
#     print(msg.voice)
@rt.inline_query(F.query == "voice")
async def mode_hand(inline: types.InlineQuery):
    results = [
        types.InlineQueryResultVoice(
            id="1",
            voice_url=v[0],
            title="raqam",
            caption="zo'r raqamlar"
        ),
        types.InlineQueryResultVoice(
            id="2",
            voice_url=v[1],
            title="salomlashuv",
        )
    ]
    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
