from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, FSInputFile

router = Router()

@router.message(CommandStart())
async def start_cmd(message: Message):
    photo_path = "img/coffee.jpg"  
    photo = FSInputFile(path=photo_path)
    
    await message.answer(
        f"""
        Welcome to Love&Cafe! 🍽️\nI'm here to help you reserve a cozy table at our cafe.\n\nJust type /book to start your reservation, and I'll guide you through the process!
        """
    )
    await message.answer_photo(
        photo=photo,
        caption="A warm welcome awaits you at Love&Cafe! ☕"
    )