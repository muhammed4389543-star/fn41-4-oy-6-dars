from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from states.expense import ExpenseState
from database import add_expense

router = Router()

@router.message(F.text == "Xarajat qo'shish")
async def process_add_expense(message: Message, state: FSMContext):
    kbs = [
        [
            InlineKeyboardButton(text="Tushlik", callback_data="cat_Tushlik"),
            InlineKeyboardButton(text="Taxi", callback_data="cat_Taxi")
        ],
        [
            InlineKeyboardButton(text="Coffee", callback_data="cat_Coffee"),
            InlineKeyboardButton(text="Boshqa", callback_data="cat_Boshqa")
        ]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kbs)
    await message.answer("Xarajat turini tanlang:\n(Masalan: Tushlik, Taxi, Coffee)", reply_markup=keyboard)
    await state.set_state(ExpenseState.category)

@router.callback_query(ExpenseState.category, F.data.startswith("cat_"))
async def process_category(callback: CallbackQuery, state: FSMContext):
    v = callback.data.split("_")
    category = v[1] if len(v) > 1 else "Noma'lum"
    
    await state.update_data(category=category)
    

    await callback.message.edit_text("Summani kiriting:")
    await state.set_state(ExpenseState.amount)

@router.message(ExpenseState.amount)
async def process_amount(message: Message, state: FSMContext):
    amount_text = message.text.replace(" ", "")
    if not amount_text.isdigit():
        await message.answer("Iltimos, summani faqat raqamlarda kiriting (masalan: 25000):")
        return
    
    amount = int(amount_text)
    data = await state.get_data()
    category = data.get('category', "Noma'lum")
    
    add_expense(message.from_user.id, category, amount)
    

    amount_formatted = f"{amount:,}".replace(",", " ")
    
    await message.answer(f"✅ Saqlandi\n\n{category} — {amount_formatted} so'm")
    await state.clear()
