from aiogram import Router, F
from aiogram.types import Message
from database import get_all_expenses
from collections import defaultdict
from datetime import datetime

router = Router()

@router.message(F.text == "Barcha xarajatlar")
async def process_history(message: Message):
    expenses = get_all_expenses(message.from_user.id)
    if not expenses:
        await message.answer("Xarajatlar tarixi bo'sh.")
        return
        
    grouped = defaultdict(list)
    for date_str, cat, amt in expenses:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        date_formatted = date_obj.strftime("%d.%m.%Y")
        grouped[date_formatted].append((cat, amt))
        
    text_blocks = []
    
    for date_formatted, items in grouped.items():
        total_day = sum(item[1] for item in items)
        total_formatted = f"{total_day:,}".replace(",", " ")
        
        block = f"{date_formatted} — {total_formatted} so'm\n\n"
        for idx, (cat, amt) in enumerate(items, 1):
            amt_formatted = f"{amt:,}".replace(",", " ")
            block += f"{idx}. {cat} — {amt_formatted}\n"
            
        text_blocks.append(block)
        
    final_text = "\n-----------------------\n\n".join(text_blocks)
    
    if len(final_text) > 4000:
        parts = [final_text[i:i+4000] for i in range(0, len(final_text), 4000)]
        for p in parts:
            await message.answer(p)
    else:
        await message.answer(final_text)
