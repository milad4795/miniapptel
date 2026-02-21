import asyncio
import json
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton

# تنظیمات
TOKEN = "8296173781:AAHD2bcDnTLi0zZJKJbEH5WjiP7QClFlITA"
WEB_APP_URL = "https://milad4795.github.io/miniapptel/"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [KeyboardButton(text="🚀 مینی اپ مهندس میلاد جعفری", web_app=WebAppInfo(url=WEB_APP_URL))]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    
    await message.answer(
        "👋 **سلام! به پورتفولیو حرفه‌ای من خوش آمدید**\n\n"
        "برای مشاهده مهارت‌ها، پروژه‌ها و ارتباط با من، از دکمه زیر استفاده کنید:",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )

@dp.message(lambda message: message.web_app_data)
async def handle_web_app_data(message: types.Message):
    try:
        data = json.loads(message.web_app_data.data)
        
        if data.get('action') == 'contact_form':
            name = data.get('name')
            subject = data.get('subject')
            message_text = data.get('message')
            telegram_id = data.get('telegramId')
            
            response = (
                f"📩 **پیام جدید از فرم تماس**\n\n"
                f"👤 نام: {name}\n"
                f"🆔 آیدی تلگرام: @{message.from_user.username or telegram_id}\n"
                f"📝 موضوع: {subject}\n"
                f"💬 پیام:\n{message_text}"
            )
            
            await message.answer(
                "✅ پیام شما با موفقیت دریافت شد!\nبه زودی با شما تماس خواهم گرفت.",
                parse_mode="Markdown"
            )
            
            logging.info(f"New contact form submission: {response}")
            
    except Exception as e:
        logging.error(f"Error: {e}")
        await message.answer("❌ خطایی رخ داد. لطفاً مجدد تلاش کنید.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
