import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import API_TOKEN, ADMINS
import database as db

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Baza yaratish
db.init_db()

# /start
@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("🎬 Salom! Kino kodini yuboring va men sizga kinoni beraman.")

# Admin video yuborishi
@dp.message(lambda msg: msg.video is not None)
async def save_video(message: types.Message):
    if message.from_user.id in ADMINS:
        if message.caption and message.caption.startswith("kod:"):
            try:
                parts = message.caption.split(" ", 1)
                code = int(parts[0].replace("kod:", "").strip())
                title = parts[1] if len(parts) > 1 else "Nomi yo'q"
                db.add_video(code, message.video.file_id, title, message.from_user.id)
                await message.reply(f"✅ Kino saqlandi! Kod: {code}, Nomi: {title}")
            except Exception as e:
                await message.reply("❌ Kod yozishda xato. Masalan: kod:256 Matrix")
        else:
            await message.reply("❌ Iltimos, caption ga kod yozing. Masalan: 'kod:256 Matrix'")
    else:
        await message.reply("❌ Siz admin emassiz")

# Foydalanuvchi kod yuborishi
@dp.message(lambda msg: msg.text and msg.text.isdigit())
async def send_video(message: types.Message):
    code = int(message.text.strip())
    file_id = db.get_video(code)
    if file_id:
        await bot.send_video(message.chat.id, file_id)
    else:
        await message.reply("❌ Bunday kodli kino topilmadi.")

# Admin uchun barcha kinolar ro'yxati
@dp.message(Command("allvideos"))
async def all_videos(message: types.Message):
    if message.from_user.id in ADMINS:
        videos = db.get_all_videos()
        if videos:
            text = "\n".join([f"🎬 {code} - {title}" for code, title in videos])
            await message.reply(text)
        else:
            await message.reply("❌ Hech qanday kino saqlanmagan.")
    else:
        await message.reply("❌ Siz admin emassiz")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

