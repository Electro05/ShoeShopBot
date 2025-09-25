from handlers.handlers import bot, dp
import asyncio
import logging
from db.methods import SQLMethods


async def main():
    await SQLMethods.create_tables()
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot,polling_timeout=30000, close_bot_session=True)

    
try:
    print('✅ Бот запущен!✅')
    asyncio.run(main())
except KeyboardInterrupt:
    print("⛔️ Бот остановлен!⛔️")
