from aiogram.fsm.state import State, StatesGroup

class ExpenseState(StatesGroup):
    category = State()
    amount = State()
