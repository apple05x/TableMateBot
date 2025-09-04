import logging
from aiogram import BaseMiddleware
from aiogram.types import Message

class HealthCheckMiddleware(BaseMiddleware):
    async def __call__(self, handler, event: Message, data):
        try:
            logging.info(
                f"Received message from user_id={event.from_user.id}, "
                f"text='{event.text or 'no text'}'"
            )
            
          
            if not event.text:
                logging.warning("Message is empty or has no text")
                await event.answer(
                    "Oops! 😔 Please send a text message or a command to continue."
                )
                return
            
            
            return await handler(event, data)
        
        except Exception as e:
            logging.error(f"Error processing message: {str(e)}")
            await event.answer(
                "Sorry, something went wrong. 😕 Please try again or contact support."
            )
            return