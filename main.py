import asyncio
import logging

from config import BOT_TOKEN

from aiogram import Dispatcher, Bot
from aiogram.fsm.storage.memory import MemoryStorage
from handlers.start import router as start_router
from handlers.booking import router as booking_router
from callbacks.confirm import router as confirm_router

from middleware.healthcheck import HealthCheckMiddleware

# Logging setup
logging.basicConfig(level=logging.INFO)

async def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found in .env file")
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    
    # Register Middleware
    dp.message.middleware(HealthCheckMiddleware())
    
    # Register routers
    routers = [start_router, booking_router, confirm_router]
    for r in routers:
        dp.include_router(r)
    
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")