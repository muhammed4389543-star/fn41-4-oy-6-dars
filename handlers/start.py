from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    kbs = [
        [KeyboardButton(text="Xarajat qo'shish")],
        [KeyboardButton(text="Bugungi xarajatlar"), KeyboardButton(text="Barcha xarajatlar")]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kbs, resize_keyboard=True)
    text = (
        "Assalomu alaykum\n\n"
        "Men xarajatlaringizni yozib boruvchi botman.\n\n"
        "Siz:\n"
        "— xarajat qo'shishingiz\n"
        "— bugungi xarajatlarni ko'rishingiz\n"
        "— barcha xarajatlarni ko'rishingiz mumkin\n\n"
        "Quyidagidan tanlang"
    )
    await message.answer(text, reply_markup=keyboard)
