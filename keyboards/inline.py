from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_confirm_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Confirm", callback_data="confirm_yes")],
        [InlineKeyboardButton(text="Cancel", callback_data="confirm_no")]
    ])