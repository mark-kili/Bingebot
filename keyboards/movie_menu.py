from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_movie_browse_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎭 Genres",
                    callback_data="browse:genres",
                ),
                InlineKeyboardButton(
                    text="📚 Collections",
                    callback_data="browse:collections",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="😊 Mood",
                    callback_data="browse:mood",
                ),
                InlineKeyboardButton(
                    text="🎲 Surprise Me",
                    callback_data="browse:surprise",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="discover",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )
