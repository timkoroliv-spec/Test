from aiogram import types, Router, F
lokatsiya = {
    "uchkoprik": [40.54383912371499, 71.06120526091661],
    "turkiya": [39.05664062380174, 35.45088494652185],
    "Rossiya":[61.151842455116785, 94.9681507530686],
    "Shvetsiya":[63.367762188916714, 10.487919394287657],
    "Islandiya":[64.97011556955101, -18.065293602168957],
    "Kanada":[59.33378416940062, -111.56521493362696],
    "Meksika":[22.12721625567065, -101.58458206733252]

}
rt = Router()
@rt.inline_query(F.query == "lokatsiya")
async def mode_hand(inline: types.InlineQuery):
    results = {
        types.InlineQueryResultLocation(
            id="1",
            title="uchko'prik",
            latitude=lokatsiya["uchkoprik"][0],
            longitude=lokatsiya["uchkoprik"][1],
        ),
        types.InlineQueryResultLocation(
            id="2",
            title="turkiya",
            latitude=lokatsiya["turkiya"][0],
            longitude=lokatsiya["turkiya"][1],
        ),
        types.InlineQueryResultLocation(
            id="3",
            title="Rossiya",
            latitude=lokatsiya["Rossiya"][0],
            longitude=lokatsiya["Rossiya"][1],
        ),
        types.InlineQueryResultLocation(
            id="4",
            title="Shvetsiya",
            latitude=lokatsiya["Shvetsiya"][0],
            longitude=lokatsiya["Shvetsiya"][1],
        ),
        types.InlineQueryResultLocation(
            id="5",
            title="Islandiya",
            latitude=lokatsiya["Islandiya"][0],
            longitude=lokatsiya["Islandiya"][1],
        ),
        types.InlineQueryResultLocation(
            id="6",
            title="Kanada",
            latitude=lokatsiya["Kanada"][0],
            longitude=lokatsiya["Kanada"][1],
        ),
        types.InlineQueryResultLocation(
            id="7",
            title="Meksika",
            latitude=lokatsiya["Meksika"][0],
            longitude=lokatsiya["Meksika"][1],
        ),
    }
    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
