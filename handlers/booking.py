from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from states.booking import BookingForm
from keyboards.inline import get_confirm_keyboard

router = Router()

@router.message(Command('book'))
async def book_handler(message: Message, state: FSMContext):
    await message.answer("""
        Let's reserve a table for you! 🎉\n\nPlease enter the date for your visit (format: DD.MM.YYYY, e.g., 04.09.2025):""")
    await state.set_state(BookingForm.date)
    
@router.message(BookingForm.date)
async def process_date(message: Message, state: FSMContext):
    try:
        from datetime import datetime
        input_date = datetime.strptime(message.text, '%d.%m.%Y')
        current_date = datetime.now().date()
        if input_date.date() < current_date:
            await message.answer(
                "Sorry, you can't book a table in the past. 😔\n\nPlease choose a date on or after today (format: DD.MM.YYYY, e.g., 04.09.2025):"
            )
            return
        await state.update_data(date=message.text)
        await message.answer(
            "Great choice! 🗓️\n\nNow, what time would you like to arrive? (format: HH:MM, e.g., 14:30):"
        )
        await state.set_state(BookingForm.time)
    except ValueError:
        await message.answer(
            "Oops, that date doesn't look right. 😔\n\nPlease use the format DD.MM.YYYY (e.g., 04.09.2025):"
        )
        
@router.message(BookingForm.time)
async def process_time(message: Message, state: FSMContext):
    try:
        from datetime import datetime
        input_time = datetime.strptime(message.text, '%H:%M').time()
        min_time = datetime.strptime('09:30', '%H:%M').time()
        max_time = datetime.strptime('22:00', '%H:%M').time()
        if input_time < min_time or input_time > max_time:
            await message.answer(
                "Sorry, we accept bookings between 09:30 and 22:00. 😔\n"
                "Please choose a time in this range (format: HH:MM, e.g., 14:30):"
            )
            return
        await state.update_data(time=message.text)
        await message.answer(
            "Perfect timing! ⏰\n"
            "How many people will be joining you for this delightful meal? (Max 5 guests)"
        )
        await state.set_state(BookingForm.people)
    except ValueError:
        await message.answer(
            "Hmm, that time format seems off. 😕\n"
            "Please use HH:MM (e.g., 14:30):"
        )

@router.message(BookingForm.people)
async def process_people(message: Message, state: FSMContext):
    if not message.text.isdigit() or int(message.text) <= 0 or int(message.text) >= 6:
        await message.answer(
            "Oh, we need a valid number of guests! 😊\n\nPlease enter a number between 1 and 5 (e.g., 4):"
        )
        return
    await state.update_data(people=int(message.text))
    await message.answer(
        "Wonderful! 🥂\nWho should we reserve the table for? Please enter your name:"
    )
    await state.set_state(BookingForm.name)
    
@router.message(BookingForm.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    data = await state.get_data()
    keyboard = get_confirm_keyboard()
    await message.answer(
        f"Almost done! Let's review your reservation:\n"
        f"📅 Date: {data['date']}\n"
        f"⏰ Time: {data['time']}\n"
        f"👥 Guests: {data['people']}\n"
        f"👤 Name: {data['name']}\n\n"
        "Does everything look good? Please confirm or cancel below:",
        reply_markup=keyboard
    )
    await state.set_state(BookingForm.confirm)