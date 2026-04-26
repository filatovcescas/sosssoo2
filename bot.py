import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

SUPPORT_USER = "Elorz"
BUY_TEXT = "Здравствуйте! Хочу купить подписку на Читы на Стендофф 2."
SUPPORT_TEXT = "Здравствуйте! У меня вопрос по поводу чита на Стендофф 2."

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def contact_url(text: str) -> str:
    return f"https://t.me/{SUPPORT_USER}?text={text.replace(' ', '%20')}"


def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="IOS", callback_data="ios"),
            InlineKeyboardButton(text="Android", callback_data="android"),
        ],
        [
            InlineKeyboardButton(text="PC", callback_data="pc"),
            InlineKeyboardButton(text="Тех поддержка", url=contact_url(SUPPORT_TEXT)),
        ]
    ])


def plans_keyboard(platform: str):
    prices = {
        "ios": [
            "1 месяц - 200 рублей",
            "6 месяцев - 499 рублей",
            "12 месяцев - 749 рублей",
        ],
        "android": [
            "1 месяц - 150 рублей",
            "6 месяцев - 350 рублей",
            "12 месяцев - 549 рублей",
        ],
        "pc": [
            "1 месяц - 200 рублей",
            "6 месяцев - 333 рублей",
            "12 месяцев - 600 рублей",
        ],
    }

    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=price, url=contact_url(BUY_TEXT))]
        for price in prices[platform]
    ])


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Здравствуйте! Вас приветствует SloyTrapka.\n\n"
        "Здесь вы можете купить подписку на Читы Standoff 2, для IOS, Android или PC.",
        reply_markup=main_menu()
    )


@dp.callback_query(F.data == "ios")
async def ios_menu(callback: CallbackQuery):
    await callback.message.answer(
        "Здесь вы можете приобрести подписку на софт для IOS.",
        reply_markup=plans_keyboard("ios")
    )
    await callback.answer()


@dp.callback_query(F.data == "android")
async def android_menu(callback: CallbackQuery):
    await callback.message.answer(
        "Здесь вы можете приобрести подписку на софт для Android.\n\n"
        "В личных сообщениях укажите нужную категорию.",
        reply_markup=plans_keyboard("android")
    )
    await callback.answer()


@dp.callback_query(F.data == "pc")
async def pc_menu(callback: CallbackQuery):
    await callback.message.answer(
        "Здесь вы можете приобрести подписку на софт для PC.",
        reply_markup=plans_keyboard("pc")
    )
    await callback.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
