import os
import requests
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types

load_dotenv()

API_URL = os.getenv("API_URL", "http://api:8000/predict")
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message()
async def handle_message(message: types.Message):
    text = message.text
    response = requests.post(API_URL, json={"text": text})
    data = response.json()
    await message.reply(f"📊 {data['label']} (score={data['score']})")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
