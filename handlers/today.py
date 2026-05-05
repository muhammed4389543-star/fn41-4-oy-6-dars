from aiogram import Router, F
from aiogram.types import Message
from database import get_today_expenses

router = Router()

@router.message(F.text == "Bugungi xarajatlar")
async def process_today(message: Message):
    expenses = get_today_expenses(message.from_user.id)
    
    if not expenses:
        await message.answer("Bugun uchun xarajatlar topilmadi.")
        return
    
    text = "Bugungi xarajatlar:\n\n"
    total = 0
    for idx, (cat, amt) in enumerate(expenses, 1):
        amt_formatted = f"{amt:,}".replace(",", " ")
        text += f"{idx}. {cat} — {amt_formatted}\n"
        total += amt
        
    total_formatted = f"{total:,}".replace(",", " ")
    text += f"\nJami:\n{total_formatted} so'm"
    
    await message.answer(text)
