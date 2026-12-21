import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.test import rt
from handlers.doc import router as doc
dp = Dispatcher()

async def main():
    bot = Bot(token)
    dp.include_router(rt)
    dp.include_router(doc)

    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("botni o'zingiz to'xtatdingiz")
    except RuntimeError:
        print("bir xil router bor")
