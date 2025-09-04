from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from database.db import save_booking

router = Router()

@router.callback_query(lambda c: c.data.startswith("confirm_"))
async def process_confirm(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if callback.data == "confirm_yes":
        save_booking(callback.from_user.id, data['date'], data['time'], data['people'], data['name'])
        await callback.message.answer(
            "Your table is reserved! 🎉\n"
            f"We look forward to welcoming {data['name']} and {data['people']} guests "
            f"on {data['date']} at {data['time']}. Enjoy your visit!"
        )
    else:
        await callback.message.answer(
            "No worries, the reservation has been cancelled. 😊\n"
            "Feel free to start a new booking with /book anytime!"
        )
    await state.clear()
    await callback.message.delete() # Remove the message with buttons
    await callback.answer()