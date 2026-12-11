import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import router as start
from handlers.all import router as all
from handlers.test import router
from handlers.ans import rt as ans

dp = Dispatcher()

async def main():
    bot = Bot(token)
    dp.include_router(ans)
    dp.include_router(start)
    dp.include_router(all)

    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("botni o'zingiz to'xtatdingiz")
    except RuntimeError:
        print("bir xil router bor")

