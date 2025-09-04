# Table Mate Bot ☕

A Telegram bot for booking tables at a cozy cafe. Built with Python and `aiogram 3.4`.

## Features
- **Book a table**: Use `/book` to reserve a table (date, time, number of guests, name).
- **Validation**: Ensures valid date (not in the past), time (09:30–22:00), and guests (1–5).
- **Database**: Stores bookings in SQLite (`bookings.db`).
- **Photo welcome**: Sends a cafe image on `/start`.
- **Error handling**: Logs messages and catches errors with middleware.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/cafe_booking_bot.git
   cd cafe_booking_bot