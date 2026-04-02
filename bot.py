from aiogram import Bot, Dispatcher
from env_reader import env_config
from handlers import register_routers
from logging import basicConfig, INFO
import asyncio

basicConfig(level=INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Initializing dispatcher and registering routers
dp = Dispatcher()
register_routers(dp)

bot = Bot(token=env_config.bot_token.get_secret_value())


async def start_polling():
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(start_polling())