from aiogram.fsm.state import State, StatesGroup

class BookingForm(StatesGroup):
    date = State()
    time = State()
    people = State()
    name = State()
    confirm = State()