from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_runtime_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⚡ Quick Watch",
                    callback_data="runtime:under_90",
                ),
                InlineKeyboardButton(
                    text="🍿 Movie Night",
                    callback_data="runtime:90_120",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🌙 All-Nighter",
                    callback_data="runtime:over_120",
                ),
                InlineKeyboardButton(
                    text="🎲 Surprise Me",
                    callback_data="runtime:any",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="browse:genres",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )
